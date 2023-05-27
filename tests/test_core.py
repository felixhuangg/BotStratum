"""Basic sanity checks to keep AuroraSignal behavior reliable."""

from datetime import datetime

from src.core import AuroraSignal, build_batch, create_signal


def test_create_signal_serialization():
    """Even mock signals should serialize cleanly."""

    signal = create_signal(base_time=datetime(2023, 4, 18, 19, 0, 0))
    payload = signal.serialize()
    assert payload["tag"].count("-") == 1
    assert isinstance(payload["intensity"], float)
    assert AuroraSignal(**signal.__dict__).tag == signal.tag


def test_build_batch_size():
    """Build a small batch and assert the size matches what we asked for."""

    batch = build_batch(count=4, base_time=datetime(2023, 4, 18, 20, 0, 0))
    assert len(batch) == 4
    assert batch[0].timestamp < batch[-1].timestamp
