# Per-package Malin review locks

Targeted reviews no longer hold the entire Malin queue. Bulk and targeted workers serialize the same package and recheck receipts under lock. Eight regression tests passed.
