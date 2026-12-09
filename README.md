# Access-Controlled Enterprise Search

A local demonstration of tenant-aware document retrieval, per-document grants, and immediate access revocation.

## Tech stack

- Python 3.10+
- SQLite through Python's standard-library `sqlite3` module

## Run

From this project folder:

```powershell
python demo.py
```

## Verified result

The demo confirmed that Alice and Bob retrieve only their permitted documents, and that Alice's results are empty after her grant is revoked. The run passed, as did `python -m compileall -q demo.py`.

Actual captured terminal output: [demo/demo-output.txt](demo/demo-output.txt).

## Scope

Uses synthetic users and documents with local SQLite queries. It has no login server, external identity provider, or vector index; it demonstrates authorization behavior, not a production search service.
