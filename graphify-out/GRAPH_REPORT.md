# Graph Report - pawnder  (2026-12-02)

## Corpus Check
- 72 files · ~46,993 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: .pgn 5, (none) 4, .example 1)

## Summary
- 1352 nodes · 3688 edges · 70 communities (54 shown, 16 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 386 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3c0b139a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MoveMatcher
- chessreader/replay.py
- chess
- test_openings.py
- test_ai.py
- ChangeReader
- GameRecord
- play.py
- LiveGame
- ._follow_camera
- EngineError
- numpy
- session.py
- calibration.py
- Memory
- service.py
- CoachService
- Calibration
- doctor.py
- __main__.py
- engine.py
- GameState
- GameSession
- ExampleEngine
- main.py
- test_engines.py
- Engine
- FrameGrabber
- .lookup
- test_display.py
- camera
- create_app
- config.yaml
- settings.py
- reader
- server.py
- Settings
- stream.py
- logging
- confirm
- hooks
- engine
- compare_occupancy
- gating.py
- Coach
- ai
- calibration
- coach
- .__init__
- HttpFeed
- health
- storage
- gate
- openings
- replay
- run_calibration
- SessionRecorder
- coach/replay.py
- argparse
- judge_game
- OccupancyReader
- Replayer
- .analyse
- my_engine.py
- opening_text
- test_stream.py
- pawnder

## God Nodes (most connected - your core abstractions)
1. `GameSession` - 92 edges
2. `Settings` - 57 edges
3. `Calibration` - 56 edges
4. `FrameGrabber` - 36 edges
5. `CoachService` - 35 edges
6. `render()` - 30 edges
7. `LiveGame` - 29 edges
8. `MoveMatcher` - 28 edges
9. `run_replay()` - 28 edges
10. `BoardCamera` - 27 edges

## Surprising Connections (you probably didn't know these)
- `test_save_load_roundtrip()` --uses--> `Calibration`  [INFERRED]
  tests/test_calibration.py → chessreader/calibration.py
- `test_board_dots_follow_every_move()` --uses--> `Calibration`  [INFERRED]
  tests/test_replay.py → chessreader/calibration.py
- `test_moves_put_back_by_hand_are_taken_back()` --uses--> `Calibration`  [INFERRED]
  tests/test_replay.py → chessreader/calibration.py
- `evaluate()` --uses--> `Calibration`  [INFERRED]
  tools/eval_sessions.py → chessreader/calibration.py
- `evaluate()` --uses--> `GateState`  [INFERRED]
  tools/eval_sessions.py → chessreader/gating.py

## Import Cycles
- None detected.

## Communities (70 total, 16 thin omitted)

### Community 0 - "MoveMatcher"
Cohesion: 0.13
Nodes (3): MoveMatcher, test_faint_black_on_dark_move_still_scores(), score()

### Community 1 - "chessreader/replay.py"
Cohesion: 0.07
Nodes (24): _calibration_for(), frames_from(), _game_start_index(), load_truth(), PlyReport, _print_report(), _record_new_moves(), run_replay() (+16 more)

### Community 2 - "chess"
Cohesion: 0.07
Nodes (37): eval_words(), move_label(), Eval, san_line(), _back_rank_mate(), _discovered(), _fork(), _hanging() (+29 more)

### Community 3 - "test_openings.py"
Cohesion: 0.13
Nodes (8): book_for(), default_book(), load_book(), OpeningBook, OpeningInfo, _parse_line(), book(), test_every_line_is_legal_and_well_formed()

### Community 4 - "test_ai.py"
Cohesion: 0.06
Nodes (23): AiConfig, AiError, ChatClient, clean(), connect(), load_env(), resolve(), Provider (+15 more)

### Community 5 - "ChangeReader"
Cohesion: 0.07
Nodes (12): ChangeReader, Detection, local_contrast(), Prepared, setup(), black_piece_on_dark(), change_px(), frame_with() (+4 more)

### Community 6 - "GameRecord"
Cohesion: 0.16
Nodes (5): CoachBridge, GameRecord, headers_of(), test_pgn_gets_eco_and_opening_tags(), test_pgn_still_saves_without_a_book()

### Community 7 - "play.py"
Cohesion: 0.13
Nodes (20): _confirm(), _blend(), draw_badge(), draw_change(), draw_choices(), draw_eval_bar(), draw_grid(), draw_hud() (+12 more)

### Community 8 - "LiveGame"
Cohesion: 0.08
Nodes (10): LiveGame, _prompt(), Frame, fake_windows(), FakeGrabber, game(), frames(), test_keys_act_on_the_new_game_after_a_reset() (+2 more)

### Community 10 - "EngineError"
Cohesion: 0.13
Nodes (6): EngineError, load_plugin(), find_stockfish(), test_configured_path_wins(), test_none_found(), test_windows_path_on_another_computer_falls_back_to_path()

### Community 11 - "numpy"
Cohesion: 0.19
Nodes (14): calibration_from_outer_corners(), CalibrationError, order_corners(), table_texture(), camera_frame(), render_board(), signed_area(), test_auto_detect_extrapolates_outer_corners() (+6 more)

### Community 12 - "session.py"
Cohesion: 0.14
Nodes (9): average_results(), ConfirmSettings, ends_ok(), Tier, tier1_ok(), tier2_ok(), Candidate, MatchResult (+1 more)

### Community 13 - "calibration.py"
Cohesion: 0.13
Nodes (16): auto_calibrate(), _auto_detect(), calibration_from_inner_corners(), calibration_from_middle_block(), canonical_grid(), detect_board(), _draw_magnifier(), find_grid() (+8 more)

### Community 14 - "Memory"
Cohesion: 0.14
Nodes (8): Memory, ordinal(), Recurrence, mistake(), test_first_occurrence_says_nothing(), test_ordinal(), test_streak_of_knight_forks(), test_takeback_forgets_mistakes()

### Community 15 - "service.py"
Cohesion: 0.14
Nodes (13): _eval_bar(), fit(), font(), render(), Screen, to_bmp(), to_png(), white_share() (+5 more)

### Community 16 - "CoachService"
Cohesion: 0.13
Nodes (5): CoachService, opening_name(), kinds(), play(), test_only_the_coached_side_is_judged_and_the_pick_carries_over()

### Community 17 - "Calibration"
Cohesion: 0.07
Nodes (13): Calibration, BoardCamera, _calibration_points(), _focal_from_homography(), orient_from_start(), square_center(), Pipeline, make_camera() (+5 more)

### Community 18 - "doctor.py"
Cohesion: 0.11
Nodes (17): cmd_ai(), cmd_doctor(), cmd_engine(), cmd_engine_analyse(), _connect(), _engine_source(), _reachable(), run_setup_command() (+9 more)

### Community 19 - "__main__.py"
Cohesion: 0.13
Nodes (12): Settings, Judge, build_service(), cmd_replay(), cmd_serve(), lan_ip(), main(), coach() (+4 more)

### Community 20 - "engine.py"
Cohesion: 0.18
Nodes (8): Analysis, EngineWorker, _san_line(), _score_text(), to_analysis(), EngineSettings, test_a_broken_plugin_turns_analysis_off_instead_of_crashing(), test_board_window_analysis_comes_from_any_engine()

### Community 21 - "GameState"
Cohesion: 0.21
Nodes (12): GameState, placement(), Update, fen_after(), test_bad_read_is_rejected_and_game_carries_on(), test_castling_and_promotion(), test_duplicate_read_is_same(), test_infers_the_move_from_a_fen() (+4 more)

### Community 22 - "GameSession"
Cohesion: 0.11
Nodes (4): looks_like_start(), GameSession, run(), add()

### Community 24 - "main.py"
Cohesion: 0.14
Nodes (14): build_parser(), cmd_check(), cmd_play(), cmd_record(), cmd_view(), load_calibration(), main(), prepare_camera() (+6 more)

### Community 25 - "test_engines.py"
Cohesion: 0.15
Nodes (8): Line, UciEngine, test_a_uci_engine_with_no_options_still_runs(), test_engine_analyse_shows_any_engine_judging_a_game(), test_engine_check_command(), test_the_checker_catches_scores_from_the_wrong_side(), test_the_template_is_loaded_by_name_from_config(), WrongSide

### Community 27 - "FrameGrabber"
Cohesion: 0.13
Nodes (3): _initial_calibration(), run_play(), FrameGrabber

### Community 28 - ".lookup"
Cohesion: 0.22
Nodes (8): board_after(), test_book_moves_from_the_start(), test_custom_start_has_no_opening(), test_first_moves_have_names(), test_known_lookups(), test_leaving_book_keeps_the_last_name(), test_lookup_does_not_change_the_board(), test_transposition_gets_the_same_name()

### Community 29 - "test_display.py"
Cohesion: 0.24
Nodes (7): badge_corner(), reset_game(), played(), new_session(), test_badges_sharing_a_square_use_different_corners(), test_render_board_with_and_without_a_question(), test_reset_starts_over_and_keeps_the_old_pgn()

### Community 30 - "camera"
Cohesion: 0.13
Nodes (15): camera, apply_controls, connect_timeout_s, extra_controls, framesize, hmirror, host, http_port (+7 more)

### Community 32 - "config.yaml"
Cohesion: 0.14
Nodes (13): logging, dir, level, pieces, conf, use_for_promotion, weights, record (+5 more)

### Community 33 - "settings.py"
Cohesion: 0.10
Nodes (15): AiSettings, CalibrationSettings, CoachSettings, ConfirmTiers, GateSettings, HealthSettings, load_settings(), LoggingSettings (+7 more)

### Community 34 - "reader"
Cohesion: 0.15
Nodes (13): reader, height_scale, min_change_px, occlusion_fraction, off_board_weight, q_in, q_in_low, q_out (+5 more)

### Community 35 - "server.py"
Cohesion: 0.23
Nodes (5): EndIn, NewGameIn, PlayerIn, PositionIn, ReplayIn

### Community 36 - "Settings"
Cohesion: 0.17
Nodes (6): make_promotion_chooser(), choose(), Services, PieceDetector, Settings, test_promotion_is_a_queen_when_the_piece_model_cannot_load()

### Community 37 - "stream.py"
Cohesion: 0.17
Nodes (4): CameraSettings, CameraControl, CameraUnreachableError, check_camera_network()

### Community 38 - "logging"
Cohesion: 0.16
Nodes (5): evaluate(), main(), Score, truth_at(), truth_positions()

### Community 39 - "confirm"
Cohesion: 0.20
Nodes (10): confirm, clear_end_q, max_off_board, max_unexplained, min_end_ratio, min_score, t1_margin, t2_margin (+2 more)

### Community 40 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, types, repos, hooks (+1 more)

### Community 42 - "engine"
Cohesion: 0.22
Nodes (9): engine, enabled, kind, multipv, options, path, plugin, show_best_moves (+1 more)

### Community 43 - "compare_occupancy"
Cohesion: 0.19
Nodes (3): compare_occupancy(), DriftMonitor, SyncReport

### Community 44 - "gating.py"
Cohesion: 0.19
Nodes (3): GateState, GateUpdate, MotionGate

### Community 45 - "Coach"
Cohesion: 0.27
Nodes (5): Coach, Comment, MoveReport, side(), Threat

### Community 46 - "ai"
Cohesion: 0.29
Nodes (7): ai, base_url, check_unsure_moves, model, provider, review_model, timeout_s

### Community 47 - "calibration"
Cohesion: 0.29
Nodes (7): calibration, canny_high, canny_low, detect_attempts, dir, max_reprojection_px, warp_size

### Community 48 - "coach"
Cohesion: 0.29
Nodes (7): coach, db, mistake_cp, player, think_time_s, threat_cp, url

### Community 49 - ".__init__"
Cohesion: 0.13
Nodes (4): SyncMonitor, board_mask(), CameraTracker, Shift

### Community 51 - "health"
Cohesion: 0.33
Nodes (6): health, drift_every_s, drift_threshold, sync_every_moves, sync_min_confidence, track_min_px

### Community 52 - "storage"
Cohesion: 0.33
Nodes (6): storage, black, exports_dir, record_frames, sessions_dir, white

### Community 53 - "gate"
Cohesion: 0.40
Nodes (5): gate, min_stable_frames, motion_fraction, pixel_threshold, stable_time_s

### Community 54 - "openings"
Cohesion: 0.50
Nodes (4): openings, book, enabled, show_book_moves

### Community 56 - "replay"
Cohesion: 0.25
Nodes (3): Feed, load_game(), replay()

### Community 58 - "run_calibration"
Cohesion: 0.22
Nodes (3): click_outer_corners(), run_calibration(), _wait_for_first_frame()

### Community 61 - "argparse"
Cohesion: 0.27
Nodes (3): build(), main(), rewrite()

### Community 62 - "judge_game"
Cohesion: 0.29
Nodes (3): _eval_text(), judge_game(), _score()

### Community 68 - "test_stream.py"
Cohesion: 0.67
Nodes (3): framesize_code(), test_framesize_lookup(), test_grabber_keeps_newest_frame()

## Knowledge Gaps
- **1 isolated node(s):** `pawnder`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 503 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `GameSession` connect `GameSession` to `MoveMatcher`, `chessreader/replay.py`, `test_ai.py`, `ChangeReader`, `GameRecord`, `play.py`, `LiveGame`, `._follow_camera`, `session.py`, `Calibration`, `engine.py`, `test_display.py`, `Settings`, `logging`, `compare_occupancy`, `gating.py`, `.__init__`, `SessionRecorder`, `OccupancyReader`?**
  _High betweenness centrality (0.086) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `GameSession` (e.g. with `LiveGame` and `looks_like_start()`) actually correct?**
  _`GameSession` has 28 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pawnder` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `MoveMatcher` be split into smaller, more focused modules?**
  _Cohesion score 0.12660028449502134 - nodes in this community are weakly interconnected._
- **Why does `CoachService` connect `CoachService` to `Replayer`, `chess`, `server.py`, `Coach`, `Memory`, `service.py`, `__main__.py`, `GameState`, `create_app`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `Settings` (e.g. with `cmd_ai()` and `cmd_doctor()`) actually correct?**
  _`Settings` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `chessreader/replay.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06766917293233082 - nodes in this community are weakly interconnected._