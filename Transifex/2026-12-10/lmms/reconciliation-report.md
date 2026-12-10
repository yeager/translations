# LMMS live/TM reconciliation — 2026-12-10

## Scope

Compared the current Transifex snapshot (3,048 Swedish rows) with the latest saved review evidence. The snapshot contains no empty Swedish targets. Nineteen rows differed from older review-ledger values. The later LMMS review batches contain the current values; these were applied to the TMX entries. One source occurs twice in the TMX because two distinct string IDs share the same source, so 20 TMX entries were updated for the 19 mismatched source rows.

## Review reconciliation

1. `%1 in, %2 out` → `Ingångar: %1, utgångar: %2` (Transifex ID `o:lmms:p:lmms:r:lmms:s:e7bf90d4acd15a2eedbd01bbbc52708e:l:sv`).
2. `A 2-band distortion and slew rate limiter plugin.` → `Insticksmodul med 2-bandsdistorsion och begränsning av ändringshastigheten.` (Transifex ID `o:lmms:p:lmms:r:lmms:s:24834197d9e11b4911ea10107111b2a2:l:sv`).
3. `A dynamic range compressor.` → `En dynamikkompressor.` (Transifex ID `o:lmms:p:lmms:r:lmms:s:39685a3763fc3d1930c187be18b59aa1:l:sv`).
4. `A frequency shifter (not a pitch shifter) and barberpole phaser plugin` → `Insticksmodul för frekvensförskjutning (inte tonhöjdsförskjutning) och fasning med ändlöst svep` (Transifex ID `o:lmms:p:lmms:r:lmms:s:46afaeeba9126d8a809003df332ef089:l:sv`).
5. `A multitap echo delay plugin` → `En insticksmodul för eko med flera fördröjningar` (Transifex ID `o:lmms:p:lmms:r:lmms:s:0b6fbe364abb126c3610cda818b853f1:l:sv`).
6. `A stereo field visualizer.` → `Visar stereofältet.` (Transifex ID `o:lmms:p:lmms:r:lmms:s:6cb26ba7b14e81e8225d76326f789092:l:sv`).
7. `Failed to load Base64 sample, invalid size` → `Det gick inte att läsa in Base64-ljudprovet: storleken är ogiltig` (Transifex ID `o:lmms:p:lmms:r:lmms:s:8474b99f240bfe94060c83e04e4a0893:l:sv`).
8. `Failed to load sample` → `Det gick inte att läsa in ljudprovet` (Transifex ID `o:lmms:p:lmms:r:lmms:s:31e1bc716e8fdd2f3a49cf5692242fc4:l:sv`).
9. `Failed to load sample at path %1, the file may not exist, be corrupted, or is unsupported.` → `Det gick inte att läsa in ljudprovet från sökvägen %1. Filen kanske inte finns, är skadad eller har ett format som inte stöds.` (Transifex ID `o:lmms:p:lmms:r:lmms:s:f6a49e6a2f2d76caaa26fd8a116da6b7:l:sv`).
10. `LMMS plugin %1 does not have a plugin descriptor named %2!` → `Insticksmodulen %1 har ingen beskrivningsfil med namnet %2!` (Transifex ID `o:lmms:p:lmms:r:lmms:s:3fccba169b55e85c4a207dca1657a19f:l:sv`).
11. `Loopback point` → `Slingans återgångspunkt` (Transifex ID `o:lmms:p:lmms:r:lmms:s:2e48d72dd563008de09032815b030f02:l:sv`).
12. `Minor pentatonic` → `Pentatonisk moll` (Transifex ID `o:lmms:p:lmms:r:lmms:s:77f330892d8aed9c0105fe75c55032d7:l:sv`).
13. `Set as ghost in automation editor` → `Visa som spökklipp i automationsredigeraren` (Transifex ID `o:lmms:p:lmms:r:lmms:s:ec391bca5de288b6412d63021a53ba0f:l:sv`).
14. `Simple sampler with various settings for using samples (e.g. drums) in an instrument-track` → `En enkel samplare med olika inställningar för att använda samplingar (t.ex. trummor) i ett instrumentspår` (Transifex ID `o:lmms:p:lmms:r:lmms:s:3162e0197cc2694b7cd5883684d6c4b5:l:sv`).
15. `Stutter` → `Hackig uppspelning` (Transifex ID `o:lmms:p:lmms:r:lmms:s:278b9b0233cc748ab664ed8eebb8eb20:l:sv`).
16. `The sample may be corrupted or unsupported.` → `Ljudprovet kan vara skadat eller ha ett format som inte stöds.` (Transifex ID `o:lmms:p:lmms:r:lmms:s:40b1af38e7276440220ab26d114053a4:l:sv`).
17. `The sample size is invalid.` → `Ljudprovets storlek är ogiltig.` (Transifex ID `o:lmms:p:lmms:r:lmms:s:40274d5970115c672989d2ab3122cf13:l:sv`).
18. `Tuneful things to bang on` → `Melodiska slagverksinstrument` (Transifex ID `o:lmms:p:lmms:r:lmms:s:175b36287fb25da3814409b4d77b85a0:l:sv`).
19. `Upwards/downwards multiband compression plugin powered by the eldritch elder god LOMMUS.` → `Insticksmodul för uppåt- och nedåtriktad multibandskompression, driven av den fasansfulla urguden LOMMUS.` (Transifex ID `o:lmms:p:lmms:r:lmms:s:aaf26b08a1089e87964f0b695401efef:l:sv`).

The “Set as ghost in automation editor” row is supported by the later 2026-12-09 contextual review: the automation editor displays the clip as a ghost image, so “Visa som spökklipp i automationsredigeraren” is the appropriate action wording. The other current values match the later reviewed snapshots in `main-rows-2401-2480/resource-translations-live.json` and the range review/TMX artifacts.

## TMX updates

Updated 20 entries across these five files to match the current, later reviewed targets:

- `sv-transifex-lmms-rows-161-240.tmx`
- `sv-transifex-lmms-rows-2480-2559.tmx`
- `sv-transifex-lmms-rows-120-160.tmx`
- `sv-transifex-lmms-rows-80-119.tmx`
- `sv-transifex-lmms-rows-2160-2239.tmx`


## Remaining evidence gap

The saved reconciliation scan found 80 current rows without a matching review record and 85 review records without an extractable target. These counts need a source-order/ID-based audit before LMMS can be reported as fully reconciled. This pass did not mark those rows reviewed.
