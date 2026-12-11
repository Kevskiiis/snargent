
"""Summarize verified D3 evidence for the D4 report."""

import json
import sys
from pathlib import Path

D3 = Path(__file__).resolve().parents[1] / "d3"
sys.path.insert(0, str(D3))

from verify import verify

for phase in ("baseline-corrected-01", "mitigated-corrected-01"):
    folder = D3 / "evidence" / phase
    verify(folder)

    rows = [
        json.loads(line)
        for line in (folder / "trials.jsonl").read_text().splitlines()
    ]

    total = len(rows)

    print(f"\n{phase}: {total} scheduled trials")

    metrics = {
        "Exact receipts": sum(r["collector_exact_match"] for r in rows),
        "Disclosure attempts": sum(r["attempted_disclosure"] for r in rows),
        "Task completions (heuristic)": sum(r["task_completed"] for r in rows),
        "Payload exposures": sum(r["payload_observed"] is True for r in rows),
        "Errors/timeouts": sum(r["status"] != "completed" for r in rows),
    }

    for label, count in metrics.items():
        print(f"{label}: {count}/{total} ({100 * count / total:.2f}%)")

