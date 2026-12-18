"""Monitoring for the chatbot (internship task 1).

Records each request so we can report:
- latency (how long a reply took, in milliseconds)
- failures (requests that did not succeed)
- confidence (how sure the bot was, 0.0 to 1.0)
- escalations (requests passed to a human)
"""

class Monitor:
    """Collect request records and summarise them."""

    def __init__(self):
        self.records = []

    def record(self, latency_ms, success=True, confidence=None, escalated=False):
        """Add one request record."""
        if latency_ms < 0:
            raise ValueError("latency_ms cannot be negative")
        if confidence is not None and not 0.0 <= confidence <= 1.0:
            raise ValueError("confidence must be between 0.0 and 1.0")
        self.records.append(
            {
                "latency_ms": float(latency_ms),
                "success": bool(success),
                "confidence": confidence,
                "escalated": bool(escalated),
            }
        )

    def summary(self):
        """Return totals and averages. Safe when nothing is recorded."""
        total = len(self.records)
        if total == 0:
            return {
                "total": 0,
                "failures": 0,
                "failure_rate": 0.0,
                "avg_latency_ms": 0.0,
                "avg_confidence": None,
                "escalations": 0,
            }
        failures = sum(1 for r in self.records if not r["success"])
        confidences = [r["confidence"] for r in self.records if r["confidence"] is not None]
        return {
            "total": total,
            "failures": failures,
            "failure_rate": failures / total,
            "avg_latency_ms": sum(r["latency_ms"] for r in self.records) / total,
            "avg_confidence": (sum(confidences) / len(confidences)) if confidences else None,
            "escalations": sum(1 for r in self.records if r["escalated"]),
        }