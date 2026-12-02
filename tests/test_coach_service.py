import time

import chess
import pytest
from fastapi.testclient import TestClient

from coach.config import Settings
from coach.judge import Judge
from coach.memory import Memory
from coach.server import create_app
from coach.service import CoachService
from engines import EngineError

FORK = "4k3/8/8/8/3n4/8/7P/R3K3 w Q - 0 1"  # White to move; h3?? allows Nc2+


@pytest.fixture
def service(tmp_path):
    try:
        engine = Judge.from_settings(time_s=0.2)
    except EngineError:
        pytest.skip("Stockfish not installed")
    yield CoachService(Settings.load(), engine, None, Memory(tmp_path / "coach.db"))
    engine.close()


def play(service: CoachService, san: str) -> None:
    board = service.game.board.copy()
    board.push_san(san)
    assert service.position(board.fen())["status"] == "move"
    deadline = time.time() + 15
    while len(service.evals) < len(board.move_stack):  # wait for the worker
        assert time.time() < deadline, "analysis took too long"
        time.sleep(0.05)


def kinds(service: CoachService) -> list[str]:
    return [f.kind for f in service.feed]


def test_only_the_coached_side_is_judged_and_the_pick_carries_over(service):
    service.new_game(player="black", fen=FORK)
    play(service, "h3")  # White's blunder, but we're coaching Black
    assert "mistake" not in kinds(service)

    service.set_player("white")
    assert service.feed[-1].text == "Now coaching white."
    row = service.memory.db.execute("SELECT player FROM games WHERE id = ?", (service.game_id,)).fetchone()
    assert row[0] == "white"

    service.new_game(fen=FORK)  # no side given: keeps the one picked last
    assert service.player == "white"
    play(service, "h3")
    assert service.feed[-1].kind == "mistake"
    assert service.game.board.peek() == chess.Move.from_uci("h2h3")


def test_player_endpoint_rejects_unknown_sides(service):
    client = TestClient(create_app(service))
    assert client.post("/player", json={"player": "both"}).json() == {"player": "both"}
    assert client.post("/player", json={"player": "purple"}).status_code == 422
    assert client.get("/api/state").json()["player"] == "both"


def test_a_recurring_weakness_links_to_its_drill_on_leak(service):
    """Two games with the same knight fork: the page gets a link to LEAK's fork drill for that player."""
    from dataclasses import replace

    from chessreader.settings import LeakSettings

    assert service.state()["leak"] == {
        "drill_url": None,
        "review_url": None,
        "import_url": None,
    }  # no username: no links

    service.s = replace(service.s, leak=LeakSettings(username="SakenEtAl"))
    for _ in range(2):
        service.new_game(player="white", fen=FORK)
        play(service, "h3")
        service.end_game("0-1")
    deadline = time.time() + 15
    while service.memory.top_weakness() is None:
        assert time.time() < deadline, "the mistakes were never stored"
        time.sleep(0.05)
    leak = service.state()["leak"]
    assert leak["drill_url"] == "https://chess.jihbinluo.com/drill/sakenetal?order=worst&motif=fork"
    assert leak["review_url"] == "https://chess.jihbinluo.com/review/sakenetal"


def test_a_finished_game_can_be_saved_for_leak(service):
    """GET /game.pgn gives a dated PGN that LEAK's Board games page can read."""
    from dataclasses import replace

    from chessreader.settings import LeakSettings

    service.s = replace(service.s, leak=LeakSettings(username="SakenEtAl"))
    service.new_game(player="white", fen=FORK)
    play(service, "h3")
    service.end_game("0-1")
    assert service.state()["leak"]["import_url"] == "https://chess.jihbinluo.com/import/sakenetal"

    response = TestClient(create_app(service)).get("/game.pgn")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("application/x-chess-pgn")
    assert "attachment" in response.headers["content-disposition"]
    text = response.text
    assert '[Result "0-1"]' in text
    assert f'[Date "{service.started_at:%Y.%m.%d}"]' in text
    assert '[Time "' in text
    assert "1. h3" in text
