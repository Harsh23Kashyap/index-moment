# Index Moment

A saved-execution workbench for understanding list-index conversion, mutation and bounds. It is an independent component study inspired by *Finding Errors in Python Programs Using Dynamic Symbolic Execution* (Sapra, Minea, Chaki, Gurfinkel and Clarke, ICTSS 2013).

The native reference is real CPython list subscription on authored benign fixtures. The website replays those records; it does not execute uploaded Python, run CutiePy or perform live symbolic execution. No official CutiePy artifact was verified. The 2013 paper is not presented as the professor’s latest work.

## Finding

Across all 1,989 frozen cases, the single-conversion, post-conversion-length model had zero semantic-signature mismatches versus native. An authored earlier-length control differed in 36 cases; an authored double-conversion control differed in 380. The signature includes the returned value or exception class, final list and callback count. This finite cohort establishes neither general equivalence nor a speedup or source-prototype defect.

Open case 104: both native and double conversion return 101, but the latter leaves [101,102] and calls the conversion twice. Compare full effects, follow the saved event sequence, then download the original case JSON or a complete event CSV.

## Reproduce

Python 3.14; no third-party Python packages. Original native runtime: CPython 3.14.7 on macOS arm64. Fresh Linux results are separately established by the successful Actions job and preserved artifact, not assumed from this instruction.

```sh
python3 study/run.py --out analysis/reproduced
python3 study/check.py analysis/reproduced
python3 study/controls.py
python3 tools/build.py
python3 tools/verify.py
python3 -m http.server 8000 --directory site
```

The run checks the prospective seal before scoring. Compare every file under `analysis/reproduced` with `results`, including the summary. Independent checking uses immutable-state simulation, explicit legal positions and no producer object classes or `operator.index`. Eight planted corruptions must be rejected. The workflow runs twice in fresh Linux and compares all 1,990 scientific files with the originals.

## Evidence and boundaries

- `SOURCE_LEDGER.md`: identities, full-paper coverage, code availability, licensing and exact CPython source ranges.
- `PROTOCOL.md`, `SEAL.json`, `inputs/cases.json`: cohort and endpoints frozen before scoring.
- `study/`, `results/`: producer, independent checker, analytic/invalid controls and every saved result.
- `FINDINGS.md`: exact denominators, first failures, interpretation and unrun work.
- `DESIGN.md`, `QA.md`: interface rationale and actually observed browser checks.
- `PUBLICATION_MANIFEST.json`: reviewed public file hashes, excluding private acquisitions and correspondence.

Original prospective commits: c974211e1732c69be727c2dd4baee42b2bf8905d, then 2e76bd95e1464ae6819fbe506b36d1ea269fa866 (prose cleanup before implementation). Source PDFs, acquired upstream code, execution logs and private contact notes are excluded. First failures were retained privately and described in FINDINGS. No paper figures or upstream CPython source are redistributed. No affiliation, endorsement, admission, advising opening or funding is implied.
