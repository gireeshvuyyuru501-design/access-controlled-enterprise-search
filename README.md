# Access-Controlled Enterprise Search

Tenant-aware retrieval, per-document permissions, and immediate revocation.

## Run and verify

Use Python 3.10 or newer. From this folder run:

```powershell
python demo.py
```

The default run uses the Python standard library and synthetic data. It raises an error if a check fails.

## Verified demo output

```text
Alice: [('Credit policy',)] | Bob: [('Clinic policy',)]
Alice after revocation: []
PASS: tenant isolation, document grants, and revocation
```

## Scope

The demo uses lexical SQL search and synthetic upstream identities. There is no login server or vector index.

## Publish

Follow [COPILOT_HANDOFF.md](COPILOT_HANDOFF.md).
