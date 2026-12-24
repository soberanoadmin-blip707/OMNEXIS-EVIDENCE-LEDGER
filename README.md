# OMNEXIS Evidence Ledger

A small, independent Python library for recording events in a hash-linked history and checking the consistency of exported records. No external dependencies.

## Quick start

Requires Python 3.10 or later. From the repository root:

```sh
python -m unittest discover -s tests -v
```

```python
from evidence_ledger import Ledger, verify
ledger = Ledger()
ledger.append({'action': 'review', 'subject': 'document-001'})
records = ledger.export()
print(verify(records))  # True
```

## Scope and limitations

Records are stored in memory only. The API appends events and exports copies. SHA-256 links records using this library's deterministic Python JSON serialization; it does not implement RFC 8785. Verification checks internal consistency, not the truth of events, identity, authorization, or external persistence. A rewritten chain or truncated suffix can pass verification without an independently retained head or checkpoint. This is not a production database or an independent certification system.

## Development

Tests use the Python standard library. Contributions and issue reports are welcome. Do not submit confidential data.

## License

MIT. See [LICENSE](LICENSE).
