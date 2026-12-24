"""A small in-memory evidence ledger for reproducible event histories."""
import hashlib
import json

GENESIS = '0' * 64


def digest(record):
    """Hash the JSON representation used by this implementation."""
    raw = json.dumps(record, sort_keys=True, separators=(',', ':'),
                     ensure_ascii=False, allow_nan=False).encode('utf-8')
    return hashlib.sha256(raw).hexdigest()


class Ledger:
    """In-memory event chain. Export returns an independent JSON copy."""
    def __init__(self):
        self._records = []

    def append(self, event):
        # Round-trip to detach caller-owned objects and reject non-JSON values.
        event = json.loads(json.dumps(event, allow_nan=False))
        previous = self._records[-1]['hash'] if self._records else GENESIS
        record = {'index': len(self._records), 'previous': previous, 'event': event}
        record['hash'] = digest(record)
        self._records.append(record)
        return record['hash']

    def export(self):
        return json.loads(json.dumps(self._records))


def verify(records):
    """Check sequence and hash links, not the truth of the underlying events."""
    previous = GENESIS
    try:
        for index, record in enumerate(records):
            if not isinstance(record, dict) or set(record) != {'index', 'previous', 'event', 'hash'}:
                return False
            if type(record['index']) is not int or record['index'] != index or record['previous'] != previous:
                return False
            body = {key: record[key] for key in ('index', 'previous', 'event')}
            if record['hash'] != digest(body):
                return False
            previous = record['hash']
        return True
    except (TypeError, ValueError, OverflowError):
        return False
