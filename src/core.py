"""Small helpers to craft mock sentiment signals."""

from __future__ import annotations

import random
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta
from typing import Iterable, List

THEMES = [
    "lunar-shift",
    "volatility-stream",
    "evening-rally",
    "silent-accumulation",
    "fading-pulse",
]

SOURCES = [
    "tx-watch",
    "desktop-terminal",
    "mobile-scan",
    "chaos-tide",
    "signal-hunter",
]


def _jitter_timestamp(base: datetime) -> datetime:
    """Fuzz a base time to make signals feel hand-crafted."""
    return base + timedelta(seconds=random.randint(-420, 900))


def _pick_tag() -> str:
    """Choose enough randomness while keeping tags readable."""
    return f"{random.choice(THEMES)}-{random.choice(SOURCES)}"


def _intensity() -> float:
    """Mock intensity so we always have a gentle number to describe."""
    return round(random.uniform(0.12, 0.88), 2)


@dataclass
class AuroraSignal:
    """Data container that can serialize itself for CLI outputs."""

    tag: str
    intensity: float
    timestamp: datetime
    commentary: str
    source: str

    def serialize(self) -> dict:
        """Flatten the structure to dict for JSON dumps."""
        payload = asdict(self)
        payload["timestamp"] = self.timestamp.isoformat()
        return payload


def create_signal(base_time: datetime | None = None) -> AuroraSignal:
    """Create a single mock signal anchored to base_time."""

    anchor = base_time or datetime.utcnow()
    timestamp = _jitter_timestamp(anchor)
    comment = random.choice(
        [
            "felt a quiet bid wall dribble in the evening glow.",
            "noticed layered limit orders that smell like a slow grind.",
            "price noise refuses to settle, so locking-in a smaller guard band.",
            "pullback whisper is louder than the rally credo tonight.",
            "momentum rocket needs a dummy check before real bets land.",
        ]
    )

    signal = AuroraSignal(
        tag=_pick_tag(),
        intensity=_intensity(),
        timestamp=timestamp,
        commentary=comment,
        source=random.choice(SOURCES),
    )
    return signal


def build_batch(count: int = 3, base_time: datetime | None = None) -> List[AuroraSignal]:
    """Create several signals to mimic a nightly review slice."""

    start = base_time or datetime.utcnow()
    signals: List[AuroraSignal] = []
    for offset in range(count):
        step_time = start + timedelta(minutes=offset * 7)
        signals.append(create_signal(step_time))
    return signals
