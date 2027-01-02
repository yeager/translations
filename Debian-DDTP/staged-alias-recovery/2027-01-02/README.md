# Staged whitespace alias retirement

Dry-run and execution retired 23 obsolete held aliases only where the exact signed MD5 source was already staged. The offline review now handles this case explicitly. Two focused tests passed.

Run `python3 -m unittest test_ddtp_staged_aliases`.
