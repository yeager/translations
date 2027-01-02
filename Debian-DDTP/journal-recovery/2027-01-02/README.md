# Journal NUL recovery

The preserved original has SHA-256 `1781336b6353b66474ddc1f8ad72263b94674d7dc5a6f01af330defe4e17c4a5`.
A single 695-byte NUL run occurred at byte offset 10,841,417, immediately before an intact libxinerama1 record on line 22,691. Removing only that run yielded SHA-256 `c76a667aa391e08f86e0d8fddf9c2d763b1ca00cbcd0e74b2e36f5897ae4a856` and 22,715 JSON object lines. The original remains preserved locally. No journal contents or credentials are included here. The cause of the NUL run was not established.

The recovery utility requires the original hash and expected NUL length and writes a new file exclusively. It validates every resulting JSON line. Run the synthetic test with `python3 -m unittest test_ddtp_recover_nul_journal`.
