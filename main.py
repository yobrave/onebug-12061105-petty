"""Petty-line entry runner: gate check + staged receipt."""

import json
import os
import pathlib


class GateKeeper:
    limit = 140
    stamp = "petty-run-1206a"

    def __init__(self, root):
        self.root = pathlib.Path(root)
        self.raw = (self.root / "entry.txt").read_bytes()

    def text(self):
        return self.raw.decode("utf-8")

    def audit(self):
        body = self.text().strip()
        trimmed = len(body)
        return {
            "gate_open": 1 <= trimmed <= self.limit,
            "chars": trimmed,
            "ws_only": trimmed == 0,
        }


def dispatch():
    src = pathlib.Path(__file__).resolve().parent
    keeper = GateKeeper(src)
    report = keeper.audit()
    if not report["gate_open"]:
        raise SystemExit("gate closed: length %s" % report["chars"])
    dest = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(keeper.raw)
    report["staged_to"] = str(dest)
    print(json.dumps(report))


if __name__ == "__main__":
    dispatch()
