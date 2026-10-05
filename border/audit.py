"""Deterministic hash-chained JSONL. Detects accidental edits; not a signed ledger."""
import json
from .manifest import digest


class AuditLog:
    def __init__(self):
        self._events = []

    def append(self, event_type, **payload):
        event = {"sequence": len(self._events), "type": event_type,
                 "previous_hash": self._events[-1]["event_hash"] if self._events else "0" * 64,
                 **payload}
        event["event_hash"] = digest(event)
        self._events.append(event)

    def jsonl(self):
        return "".join(json.dumps(e, sort_keys=True, ensure_ascii=False, allow_nan=False) + "\n"
                       for e in self._events)


def verify_jsonl(text: str) -> bool:
    previous = "0" * 64
    try:
        for i, line in enumerate(text.splitlines()):
            event = json.loads(line)
            if not isinstance(event, dict) or type(event.get("sequence")) is not int:
                return False
            if not isinstance(event.get("type"), str) or not event["type"]:
                return False
            if not isinstance(event.get("event_hash"), str) or len(event["event_hash"]) != 64:
                return False
            recorded_hash = event.pop("event_hash")
            if event["sequence"] != i or event["previous_hash"] != previous or digest(event) != recorded_hash:
                return False
            previous = recorded_hash
        return True
    except (ValueError, TypeError, KeyError):
        return False
