"""Replay one fictional maintenance case in server acceptance order."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Event:
    uid: str
    revision: int
    action: str
    actor: str
    evidence: str = ""


def replay(events):
    seen = {}
    state, technician = "new", None
    for e in events:
        if not e.uid.strip() or not e.actor.strip() or e.actor != e.actor.strip():
            raise ValueError("missing or malformed identity")
        if e.uid in seen:
            if seen[e.uid] == e:
                continue
            raise ValueError("event ID conflict")
        if e.revision != len(seen):
            raise ValueError("revision conflict")
        if state == "new" and e.action == "report":
            state = "open"
        elif state == "open" and e.action == "repair":
            state, technician = "pending", e.actor
        elif state == "pending" and e.action in ("pass", "fail"):
            if technician == e.actor or not e.evidence.strip():
                raise ValueError("independent recheck and reference required")
            state = "verified" if e.action == "pass" else "open"
        else:
            raise ValueError("invalid transition")
        seen[e.uid] = e
    return state, len(seen)


DEMO = [
    Event("a", 0, "report", "A"),
    Event("b", 1, "repair", "B"),
    Event("c", 2, "fail", "C", "mock-01"),
    Event("d", 3, "repair", "B"),
    Event("e", 4, "pass", "C", "mock-02"),
]

if __name__ == "__main__":
    for i, event in enumerate(DEMO, 1):
        print(event.action, replay(DEMO[:i]))
