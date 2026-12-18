import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from monitoring import Monitor


def test_empty_summary_is_safe():
    summary = Monitor().summary()
    assert summary["total"] == 0
    assert summary["avg_confidence"] is None


def test_records_total():
    monitor = Monitor()
    monitor.record(100)
    monitor.record(200)
    assert monitor.summary()["total"] == 2


def test_counts_failures():
    monitor = Monitor()
    monitor.record(100, success=True)
    monitor.record(100, success=False)
    summary = monitor.summary()
    assert summary["failures"] == 1
    assert summary["failure_rate"] == 0.5


def test_average_latency():
    monitor = Monitor()
    monitor.record(100)
    monitor.record(300)
    assert monitor.summary()["avg_latency_ms"] == 200.0


def test_average_confidence():
    monitor = Monitor()
    monitor.record(100, confidence=0.9)
    monitor.record(100, confidence=0.5)
    assert monitor.summary()["avg_confidence"] == pytest.approx(0.7)


def test_counts_escalations():
    monitor = Monitor()
    monitor.record(100, escalated=True)
    monitor.record(100)
    assert monitor.summary()["escalations"] == 1


def test_negative_latency_is_rejected():
    with pytest.raises(ValueError):
        Monitor().record(-1)


def test_bad_confidence_is_rejected():
    with pytest.raises(ValueError):
        Monitor().record(100, confidence=1.5)