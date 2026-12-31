#!/usr/bin/env python3
"""Drain prior comparisons before preparing and applying the next review batch."""
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run_cycle(account, limit=20, run=subprocess.run):
    if account not in ('axel', 'alma') or not 1 <= limit <= 20:
        raise ValueError('Invalid account or batch size')
    for phase in ('apply', 'compare', 'apply'):
        result = run([sys.executable, '-u', str(ROOT / 'ddtp_ordered_model_worker.py'),
                      '--account', account, '--phase', phase, '--limit', str(limit)], cwd=ROOT)
        if result.returncode:
            return result.returncode
    return 0


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('account', choices=('axel', 'alma'))
    parser.add_argument('--limit', type=int, default=20)
    args = parser.parse_args()
    sys.exit(run_cycle(args.account, args.limit))
