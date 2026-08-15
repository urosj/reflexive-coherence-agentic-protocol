# Implementation Source

This directory is for executable implementation code.

Examples:

- protocol linters
- structural basin CLIs
- graph schemas
- schema utilities
- basin integrity checkers
- support scripts used by implementation basins
- focused utility scripts under `utils/`

Keep source code here rather than mixing it into specification documents or basin artifact directories.

## V5 executable runtime

The installed V5 support layer consists of:

- `v5_runtime.py` — record validation, state-aware event authorization, and
  authority-preserving transition checks
- `v5_contract.json` — reviewed closed-interface and requirement trace
- `tests/test_v5_runtime.py` — the 72-test executable conformance suite
- `tests/fixtures/v5_records.json` — source-derived record fixtures

Read [../specifications/v5-executable-runtime.md](../specifications/v5-executable-runtime.md)
before using the runtime. It defines the judgment boundary: callers assert
event truth and open placement judgments; the runtime verifies only the closed
mechanical contract.

Run its tests from the repository root with:

```bash
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover \
  -s implementation/src/tests -p 'test_v5_runtime.py'
```

Use `utils/` for scoped implementation helpers that are executable but not
large enough to be their own top-level implementation line.
