# Reproducibility package — JTAS DES-RAG Subnetting

This repository accompanies a **parametric discrete-event simulation** study, not a measured deployment or a classroom learning-outcomes trial. Model service-time and error-rate inputs are illustrative. All existing experiment outputs are preserved exactly as provided by the author.

## Contents

- `src/engine.py`: closed-queue simulation engine (SimPy).
- `src/exps.py`: eight experiment groups (2,880 total replications).
- `src/validator.py`: deterministic IPv4 subnet calculator.
- `src/vv.py`: analytic queue comparisons and 100,030 validator tests.
- `src/analyze.py`, `src/make_figs2.py`: analysis/figures scripts (may rely on intended output filenames).
- `data/res_*.csv`: eight original 2,880-run datasets.
- `data/vv_results_archived.json`: **archived** verification report (not evidence that verification was rerun during this packaging step).
- `figures/`: published figure exports.
- `check_data.py`: data consistency checks that require **no third-party packages**.
- `run_all.py`, `compare_reproduced.py`, `run_verification.py`: commands for reviewers.
- `SHA256SUMS.txt`: SHA-256 of original research code, data, and images in this package.

## Reproduce (Google Colab or local Python)

1. Extract the ZIP, or clone the repository. Open a terminal in its top-level folder.
2. Install dependencies: `python -m pip install -r requirements.txt`.
3. Check the archived data: `python check_data.py`.
4. Re-run the simulations: `python run_all.py`. This writes to `reproduced/` and never overwrites the archived CSVs.
5. Compare with original data: `python compare_reproduced.py`.
6. Re-run the verification: `python run_verification.py`. It writes a **new** `reproduced/vv_results.json`.

Python 3.12 and SimPy 4.1.2 were reported in the manuscript; Python 3.13 was used in the supplied Colab output. Other dependency versions are **not pinned** because the exact versions from the initial execution were not provided. To establish a fully locked environment, record `python --version` and `python -m pip freeze > environment_freeze.txt` after a successful run and add that file to the repository.

## Model interpretation / validity limits

- Every user makes sequential attempts separated by a think time (closed system).
- Timeout cancels both queued and actively serving work and releases resources immediately in this model; a real LLM server may continue work after client disconnect.
- Retry happens once after timeout or queue rejection, after a five-second delay.
- `submitted = completed + timeouts + rejected + active_end` is checked per run.
- `timeout_rate` and `reject_rate` count **attempts**, not unique questions or users. The metric `p95_all` excludes rejected attempts and unfinished attempts at the end of the run.
- For S2A, parsed numeric responses are corrected by an idealized oracle; the DES does not dynamically call `validator.py` for every sampled question. The separate validator test checks arithmetic implementation, not pedagogical accuracy.
- Paired random streams are shared by user ID and seed, but different completion histories can produce different numbers of questions per architecture.
- Work is **verified against model/analytic checks**; no real-school system validation was performed.

## Provenance and integrity

The supplied Google Colab archive previously contained 2,880 rerun records identical byte-for-byte to archived CSVs across all eight groups. That comparison does not independently establish new execution of `vv.py`; the archived `vv_results_archived.json` must not be represented as a fresh test log. `SHA256SUMS.txt` provides file-integrity checks, not proof of authenticity.

## Before making this repository public

Confirm author ownership and redistribution rights for source code, figures, and data. Add license and repository URL only once decided; no license is assumed. Remove any personal details if added. Record actual environment versions and a separately captured verification log. Update the manuscript's repository placeholder only after URL creation.
