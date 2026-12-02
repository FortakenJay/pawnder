# DECISIONS

Settled. Each line: the choice, then the reason. Full versions: `docs/humans/Decision-log.md`.

| Choice | Reason |
|---|---|
| Moves are read from image change + legality, not piece detection | YOLO found 9 to 15 of 32 pieces on this camera |
| The engine never picks the played move | Otherwise blunders get "corrected" in the record |
| Unsure → ask; never guess | Target is 0 wrong accepts |
| Engine behind one contract (`engines/base.py`) | Forkers plug in their own engine; UCI or Python |
| Socket scores are White's point of view | One place for the sign bug; the checker tests it |
| Only announced UCI options are set | Young engines lack Threads / MultiPV / WDL |
| One OpenAI-compatible AI client, provider table | Any key works; no vendor SDKs |
| Gemini is the default provider | Free key |
| The AI words; engine numbers decide | Models invent chess when asked to analyse |
| Template fallback on every AI call | The game never waits on the network |
| Settings in `config.yaml`, secrets in `.env` | One place to configure |
| Camera and coach are separate processes over HTTP | Either runs alone; any FEN source can feed the coach |
| Two repos: Chess YOLO Vision (eyes + engine socket) and Pawnder (that + `coach/`) | A forker with an engine gets the reader without the coach; shared folders are identical copies |
| The laptop renders the e-paper image | Layout changes need no reflash |
| Coach page is one HTML file, no build | A forker can read it top to bottom |
| Third-party skills locked in `skills-lock.json`, not committed | Size and licensing |
| Graph is code-only (`.graphifyignore`) | Rebuild is free and deterministic |
| YOLO is an optional extra (`.[yolo]`) | PyTorch is gigabytes; only promotions need it |
