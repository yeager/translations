# Hunspell-SV-undantag — EasyTAG

`hunspell -d sv_SE -l` flaggade 105 token i den fullständigt granskade katalogen. Varje token kontrollerades i sammanhang. De kvarvarande flaggorna är projektnamn och medienamn (EasyTAG, Ogg, MusePack, WavPack), ljudformat och kodekar, teckenkodningar, CDDB-/DLM-/CRC-termer, tekniska identifierare, giltiga svenska sammansättningar och böjningar samt fristående ord som förekommer i exempel eller taggar. Acceleratorunderstreck och markup kan också dela upp ord för ordlistan. Inga uppenbara svenska stavfel återstår.

Den fullständiga rålistan finns i `hunspell-unknown-2026-12-03.txt`; indata som kontrollerades finns i `hunspell-input-2026-12-03.txt`.
