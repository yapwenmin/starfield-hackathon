"""Message bus: every handoff between agents goes through here and is logged.
LocalBus works offline. BandBus is where BAND gets wired in (fill send() once the API is known)."""
import json
import os
import time


class LocalBus:
    def __init__(self, log_path="logs/handoffs.jsonl"):
        self.log_path = log_path
        os.makedirs(os.path.dirname(log_path) or ".", exist_ok=True)

    def send(self, sender, recipient, kind, content, why=""):
        msg = {"t": round(time.time(), 2), "from": sender, "to": recipient,
               "kind": kind, "why": why, "content": content}
        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(msg) + "\n")
        print(f"[{sender} -> {recipient}] {kind}: {why}")
        return msg


class BandBus(LocalBus):
    """TODO: forward each message through BAND (MCP/API). Keep the local log too, as evidence."""

    def send(self, sender, recipient, kind, content, why=""):
        msg = super().send(sender, recipient, kind, content, why)
        # TODO(BAND): publish `msg` via BAND here
        return msg
