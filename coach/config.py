"""The coach's settings, read from the same config.yaml as the camera. Secrets stay in .env.

The camera's settings model (chessreader/settings.py) knows only `coach.url` and `coach.player`.
The rest of the `coach:` block belongs to the coach and is read here.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml
from pydantic import BaseModel, Field

from chessreader.settings import (
    DEFAULT_CONFIG,
    AiSettings,
    EngineSettings,
    LeakSettings,
    load_settings,
    resolve_path,
)


class CoachOptions(BaseModel):
    """The coach's part of the `coach:` block in config.yaml."""

    mistake_cp: int = 150  # speak when a move loses at least this many centipawns (300+ is a blunder)
    threat_cp: int = 250  # warn when the opponent threatens to win at least this much
    think_time_s: float = Field(0.4, gt=0)  # engine time per position
    db: str = "coach.db"  # memory of past games


@dataclass(frozen=True)
class Settings:
    engine: EngineSettings  # which engine judges (config.yaml: engine)
    ai: AiSettings  # which AI words the comments (config.yaml: ai; the key is in .env)
    engine_time_s: float
    player: str  # side being coached at startup: white, black or both
    mistake_cp: int
    threat_cp: int
    db_path: Path
    leak: LeakSettings = field(default_factory=LeakSettings)  # links to the training site; off without a username

    @classmethod
    def load(cls, config_path: str | Path = DEFAULT_CONFIG) -> Settings:
        cfg = load_settings(config_path)
        raw = yaml.safe_load(Path(config_path).read_text(encoding="utf-8")) or {}
        own = CoachOptions(**{k: v for k, v in (raw.get("coach") or {}).items() if k in CoachOptions.model_fields})
        return cls(
            engine=cfg.engine,
            ai=cfg.ai,
            engine_time_s=own.think_time_s,
            player=cfg.coach.player or "white",
            mistake_cp=own.mistake_cp,
            threat_cp=own.threat_cp,
            db_path=resolve_path(own.db),
            leak=cfg.leak,
        )
