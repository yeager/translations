# 0 A.D. Technologies (Swedish)

Reviewed against the live Transifex resource on 2026-12-14. All 528 source/target rows were checked and read back; all 528 are marked reviewed. No target is empty.

Compared the complete earlier reviewed PO, including plural forms, to avoid duplicate work. Five strings were corrected: the shared bonus name *Times of War* was aligned with the Civilizations resource (*Krigstid*), the two Athenian descriptions were clarified, the Persian phase text was made consistent, and a missing final stop was added after the required shipwright technology. The book/tech term *Tyrtaean Paeans* uses the Swedish historical term *paianer*.

`msgfmt` parsed all 528 entries. `l10n-lint` found no errors; its single end-stop warning is a false positive because the English source places sentence punctuation inside the quoted technology name, while Swedish places it outside: *Kräver ”Skeppsbyggare”.* svlang found no anglicisms or writing-rule errors. Five corrected strings scored 10/10 naturalness.
