# Graph Report - pawnder  (2026-12-02)

## Corpus Check
- 74 files · ~47,709 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: .pgn 5, (none) 4, .example 1)

## Summary
- 1382 nodes · 3737 edges · 75 communities (50 shown, 25 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 359 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6f96e896`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- MoveMatcher
- test_replay.py
- chess
- GameRecord
- test_ai.py
- ChangeReader
- LiveGame
- play.py
- LiveGame
- GameSession
- EngineError
- numpy
- session.py
- ndarray
- render
- CoachService
- Calibration
- Settings
- __main__.py
- engine.py
- GameState
- GameSession
- ExampleEngine
- main.py
- test_engines.py
- Engine
- FrameGrabber
- chessreader/replay.py
- test_display.py
- camera
- create_app
- config.yaml
- settings.py
- reader
- server.py
- make_promotion_chooser
- check_camera_network
- logging
- confirm
- hooks
- service.py
- engine
- compare_occupancy
- gating.py
- time
- ai
- calibration
- coach
- compare_occupancy
- HttpFeed
- health
- storage
- gate
- openings
- replay
- make_figures.py
- load_settings
- __main__.py
- argparse
- LlmJudge
- looks_like_start
- Replayer
- .analyse
- my_engine.py
- board_mask
- pawnder
- pieces
- MoveLog

## God Nodes (most connected - your core abstractions)
1. `GameSession` - 90 edges
2. `Settings` - 57 edges
3. `Calibration` - 55 edges
4. `FrameGrabber` - 35 edges
5. `render()` - 30 edges
6. `CoachService` - 28 edges
7. `MoveMatcher` - 28 edges
8. `GameRecord` - 28 edges
9. `run_replay()` - 28 edges
10. `resolve_path()` - 27 edges

## Surprising Connections (you probably didn't know these)
- `Settings` --uses--> `AiSettings`  [INFERRED]
  coach/config.py → chessreader/settings.py
- `Settings` --uses--> `LeakSettings`  [INFERRED]
  coach/config.py → chessreader/settings.py
- `test_keys_start_reset_and_quit()` --uses--> `Phase`  [INFERRED]
  tests/test_play.py → chessreader/session.py
- `test_unknown_and_out_of_phase_keys_are_ignored()` --uses--> `Phase`  [INFERRED]
  tests/test_play.py → chessreader/session.py
- `test_moves_put_back_by_hand_are_taken_back()` --uses--> `Phase`  [INFERRED]
  tests/test_replay.py → chessreader/session.py

## Import Cycles
- None detected.

## Communities (75 total, 25 thin omitted)

### Community 0 - "MoveMatcher"
Cohesion: 0.08
Nodes (6): BoardCamera, square_center(), MoveMatcher, Pipeline, test_faint_black_on_dark_move_still_scores(), score()

### Community 1 - "test_replay.py"
Cohesion: 0.12
Nodes (12): _play(), _session_with_hand_off_board(), test_board_dots_follow_every_move(), test_camera_bumped_mid_game_is_followed(), test_dark_board_start_keeps_the_calibration_that_fits(), test_hand_resting_by_a_corner_is_not_a_move(), test_moves_put_back_by_hand_are_taken_back(), test_quick_players_never_cause_wrong_accepts() (+4 more)

### Community 2 - "chess"
Cohesion: 0.07
Nodes (35): Coach, Comment, eval_words(), move_label(), MoveReport, side(), Threat, Eval (+27 more)

### Community 3 - "GameRecord"
Cohesion: 0.05
Nodes (24): CoachBridge, book_for(), default_book(), load_book(), OpeningBook, OpeningInfo, _parse_line(), say_where_to_review() (+16 more)

### Community 4 - "test_ai.py"
Cohesion: 0.07
Nodes (22): AiConfig, AiError, ChatClient, clean(), connect(), load_env(), resolve(), Provider (+14 more)

### Community 5 - "ChangeReader"
Cohesion: 0.09
Nodes (10): ChangeReader, OccupancyReader, Prepared, black_piece_on_dark(), change_px(), frame_with(), test_black_piece_on_dark_square_registers(), test_exposure_fit_thrown_off_does_not_shift_every_pixel() (+2 more)

### Community 6 - "LiveGame"
Cohesion: 0.10
Nodes (3): LiveGame, _prompt(), Services

### Community 7 - "play.py"
Cohesion: 0.12
Nodes (12): _blend(), draw_badge(), draw_change(), draw_choices(), draw_mask_outline(), draw_points(), draw_soft_arrow(), highlight_move() (+4 more)

### Community 8 - "LiveGame"
Cohesion: 0.16
Nodes (8): Frame, fake_windows(), FakeGrabber, game(), frames(), test_keys_act_on_the_new_game_after_a_reset(), test_keys_start_reset_and_quit(), test_unknown_and_out_of_phase_keys_are_ignored()

### Community 10 - "EngineError"
Cohesion: 0.11
Nodes (9): EngineError, Line, load_plugin(), find_stockfish(), UciEngine, test_configured_path_wins(), test_none_found(), test_windows_path_on_another_computer_falls_back_to_path() (+1 more)

### Community 11 - "numpy"
Cohesion: 0.15
Nodes (22): calibration_from_inner_corners(), calibration_from_middle_block(), calibration_from_outer_corners(), CalibrationError, canonical_grid(), detect_board(), _handedness(), load_reference() (+14 more)

### Community 12 - "session.py"
Cohesion: 0.16
Nodes (8): average_results(), ConfirmSettings, ends_ok(), Tier, tier1_ok(), tier2_ok(), Candidate, MatchResult

### Community 13 - "ndarray"
Cohesion: 0.13
Nodes (6): click_outer_corners(), _draw_magnifier(), edge_map(), find_grid(), find_inner_corners(), grid_error()

### Community 14 - "render"
Cohesion: 0.17
Nodes (13): make_camera(), render(), assert_all_correct(), play_and_match(), setup(), test_en_passant(), test_no_change_gives_no_positive_move(), test_opening_with_captures_and_castling() (+5 more)

### Community 15 - "CoachService"
Cohesion: 0.05
Nodes (26): _eval_bar(), fit(), font(), render(), Screen, to_bmp(), to_png(), white_share() (+18 more)

### Community 17 - "Calibration"
Cohesion: 0.11
Nodes (6): Calibration, _calibration_points(), _focal_from_homography(), orient_from_start(), rotate_saved(), table_texture()

### Community 18 - "Settings"
Cohesion: 0.16
Nodes (12): cmd_ai(), cmd_doctor(), cmd_engine(), cmd_engine_analyse(), _connect(), _engine_source(), _eval_text(), judge_game() (+4 more)

### Community 19 - "__main__.py"
Cohesion: 0.14
Nodes (9): EngineSettings, CoachOptions, Settings, Judge, build_service(), coach(), engine(), service() (+1 more)

### Community 20 - "engine.py"
Cohesion: 0.31
Nodes (4): Analysis, _san_line(), _score_text(), to_analysis()

### Community 21 - "GameState"
Cohesion: 0.15
Nodes (14): GameState, placement(), Update, _after(), misread(), fen_after(), test_bad_read_is_rejected_and_game_carries_on(), test_castling_and_promotion() (+6 more)

### Community 24 - "main.py"
Cohesion: 0.12
Nodes (20): _confirm(), draw_eval_bar(), draw_grid(), draw_hud(), draw_occupancy(), draw_quad(), put_text(), cmd_check() (+12 more)

### Community 25 - "test_engines.py"
Cohesion: 0.16
Nodes (8): EngineWorker, load_engine(), test_a_broken_plugin_turns_analysis_off_instead_of_crashing(), test_a_wrong_setting_says_what_to_fix(), test_board_window_analysis_comes_from_any_engine(), test_shipped_python_engines_meet_the_contract(), test_the_judge_turns_mate_lines_into_big_scores(), test_the_template_is_loaded_by_name_from_config()

### Community 27 - "FrameGrabber"
Cohesion: 0.09
Nodes (10): auto_calibrate(), _auto_detect(), replace_attempts(), run_calibration(), _initial_calibration(), render_camera(), run_play(), _wait_for_first_frame() (+2 more)

### Community 28 - "chessreader/replay.py"
Cohesion: 0.22
Nodes (6): load_truth(), PlyReport, _print_report(), _record_new_moves(), run_replay(), _summarize()

### Community 29 - "test_display.py"
Cohesion: 0.24
Nodes (9): badge_corner(), Phase, played(), setup(), frame(), new_session(), test_badges_sharing_a_square_use_different_corners(), test_render_board_with_and_without_a_question() (+1 more)

### Community 30 - "camera"
Cohesion: 0.13
Nodes (15): camera, apply_controls, connect_timeout_s, extra_controls, framesize, hmirror, host, http_port (+7 more)

### Community 32 - "config.yaml"
Cohesion: 0.15
Nodes (12): leak, url, username, logging, dir, level, record, dir (+4 more)

### Community 33 - "settings.py"
Cohesion: 0.07
Nodes (23): _base(), drill_url(), leak_motif(), review_url(), AiSettings, CalibrationSettings, CameraSettings, CoachSettings (+15 more)

### Community 34 - "reader"
Cohesion: 0.15
Nodes (13): reader, height_scale, min_change_px, occlusion_fraction, off_board_weight, q_in, q_in_low, q_out (+5 more)

### Community 35 - "server.py"
Cohesion: 0.23
Nodes (5): EndIn, NewGameIn, PlayerIn, PositionIn, ReplayIn

### Community 36 - "make_promotion_chooser"
Cohesion: 0.17
Nodes (5): make_promotion_chooser(), choose(), Detection, PieceDetector, test_promotion_is_a_queen_when_the_piece_model_cannot_load()

### Community 38 - "logging"
Cohesion: 0.23
Nodes (6): frames_from(), evaluate(), main(), Score, truth_at(), truth_positions()

### Community 39 - "confirm"
Cohesion: 0.20
Nodes (10): confirm, clear_end_q, max_off_board, max_unexplained, min_end_ratio, min_score, t1_margin, t2_margin (+2 more)

### Community 40 - "hooks"
Cohesion: 0.20
Nodes (9): entry, id, language, name, pass_filenames, types, repos, hooks (+1 more)

### Community 42 - "engine"
Cohesion: 0.22
Nodes (9): engine, enabled, kind, multipv, options, path, plugin, show_best_moves (+1 more)

### Community 45 - "time"
Cohesion: 0.20
Nodes (7): Check, check_engine(), _legal_pv(), passed(), report(), _white_score(), test_the_checker_catches_scores_from_the_wrong_side()

### Community 46 - "ai"
Cohesion: 0.29
Nodes (7): ai, base_url, check_unsure_moves, model, provider, review_model, timeout_s

### Community 47 - "calibration"
Cohesion: 0.29
Nodes (7): calibration, canny_high, canny_low, detect_attempts, dir, max_reprojection_px, warp_size

### Community 48 - "coach"
Cohesion: 0.29
Nodes (7): coach, db, mistake_cp, player, think_time_s, threat_cp, url

### Community 49 - "compare_occupancy"
Cohesion: 0.17
Nodes (3): compare_occupancy(), SyncMonitor, SyncReport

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

### Community 58 - "make_figures.py"
Cohesion: 0.25
Nodes (4): _calibration_for(), _game_start_index(), SessionHooks, main()

### Community 59 - "load_settings"
Cohesion: 0.20
Nodes (5): build_parser(), main(), load_settings(), test_engine_analyse_shows_any_engine_judging_a_game(), test_engine_check_command()

### Community 60 - "__main__.py"
Cohesion: 0.33
Nodes (4): cmd_replay(), cmd_serve(), lan_ip(), main()

### Community 61 - "argparse"
Cohesion: 0.27
Nodes (3): build(), main(), rewrite()

### Community 70 - "pieces"
Cohesion: 0.50
Nodes (4): pieces, conf, use_for_promotion, weights

## Knowledge Gaps
- **1 isolated node(s):** `pawnder`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 520 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `GameSession` connect `GameSession` to `MoveMatcher`, `test_replay.py`, `GameRecord`, `ChangeReader`, `LiveGame`, `play.py`, `session.py`, `render`, `Calibration`, `Settings`, `engine.py`, `GameSession`, `main.py`, `FrameGrabber`, `chessreader/replay.py`, `test_display.py`, `logging`, `compare_occupancy`, `gating.py`, `compare_occupancy`, `make_figures.py`, `LlmJudge`, `looks_like_start`, `MoveLog`?**
  _High betweenness centrality (0.117) - this node is a cross-community bridge._
- **Are the 22 inferred relationships involving `GameSession` (e.g. with `_record_new_moves()` and `Calibration`) actually correct?**
  _`GameSession` has 22 INFERRED edges - model-reasoned connections that need verification._
- **What connects `pawnder` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `MoveMatcher` be split into smaller, more focused modules?**
  _Cohesion score 0.0777323202805377 - nodes in this community are weakly interconnected._
- **Why does `Settings` connect `Settings` to `MoveMatcher`, `settings.py`, `test_replay.py`, `make_promotion_chooser`, `LiveGame`, `play.py`, `LiveGame`, `GameSession`, `load_settings`, `session.py`, `render`, `Calibration`, `main.py`, `make_figures.py`, `FrameGrabber`, `chessreader/replay.py`, `test_display.py`, `LlmJudge`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `Settings` (e.g. with `cmd_ai()` and `cmd_doctor()`) actually correct?**
  _`Settings` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `test_replay.py` be split into smaller, more focused modules?**
  _Cohesion score 0.11692307692307692 - nodes in this community are weakly interconnected._