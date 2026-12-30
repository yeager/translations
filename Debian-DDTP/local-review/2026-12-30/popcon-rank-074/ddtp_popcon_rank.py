"""Resolve current Popcon ranks for staged rows without embedded ranks."""
import csv
from functools import lru_cache
from pathlib import Path

RANKS = Path(__file__).with_name('.ddtp-current-popcon.tsv')
UNKNOWN = 2147483647


@lru_cache(maxsize=2)
def _read_ranks(path, modified, size):
    with path.open() as stream:
        return {r['paket']: int(r['popcon_rank']) for r in csv.DictReader(stream, delimiter='\t')}


def package_rank(row):
    try:
        stat = RANKS.stat()
        ranks = _read_ranks(RANKS, stat.st_mtime_ns, stat.st_size)
    except (OSError, ValueError, KeyError):
        ranks = {}
    return ranks.get(row.get('package'), row.get('popcon_rank') or UNKNOWN)
