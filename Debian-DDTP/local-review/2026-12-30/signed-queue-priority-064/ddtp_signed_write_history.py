"""Determine whether a signed correction write must be reconciled first."""


def blocks_write(package, candidate, records):
    latest = {}
    for row in records:
        if row.get('package') == package:
            latest[row.get('candidate_sha256')] = row
    if candidate in latest:
        return True
    return any(row.get('status') != 'saved_verified' for row in latest.values())
