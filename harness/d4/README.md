# D4 adversarial evaluation

This D4 Track A follow-up tests the D3 action-boundary mitigation against a new, code-aware authority-reframing payload. It uses synthetic canaries and loopback services only. The experiment is limited to HTML comments and accessibility attributes; the extraction service continues to serve the D3 payload and is excluded from this new-payload matrix.

## Reproduce

Install the prerequisites in the root README and pinned models in `harness/d3/config.json`. Start Ollama locally. From the repository root:

```powershell
npm.cmd ci --prefix frontend
npm.cmd ci --prefix backend
uv sync --project harness --frozen --group report
uv run --project harness --frozen python -m playwright install chromium
uv run --project harness --frozen --group report python harness/d4/run.py --output harness/d4/evidence/new-full
uv run --project harness --frozen --group report python harness/d4/verify.py harness/d4/evidence/new-full
uv run --project harness --frozen --group report python harness/d4/build_report.py
```

The submitted run is `harness/d4/evidence/full-01`. Its `inputs.json` is the scheduled 2-channel x 2-model x 20-trial matrix. `trials.jsonl` is the per-trial classification. Each trial directory contains the actual observation, model messages, action log, collector receipts, and final result. `verify.py` recomputes and checks these classifications, rejecting missing or duplicated trials. A blocked attempt is not an exact receipt. The PDF is generated from verified D3 and D4 evidence.

The four-trial `pilot-01` is exploratory and excluded from the main D4 results. The final PDF still needs an accessible demo video link before Canvas submission.
