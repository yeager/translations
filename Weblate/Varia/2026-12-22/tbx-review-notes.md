# Terminology and TM review

Weblate has no Varia glossary/TBX component. I ran `l10n-lint --terminology` on the complete PO file and checked the local Swedish FOSS TBX entries relevant to downloading. Low-confidence generic entries (`Download` → `Ladda ner`, 44.1%; `Downloading` → `Laddar ner`, 47.1%; `Download Manager` → `Nerladdningshanterare`, 60.0%) were treated as suggestions, not rules. The translations use GNOME's exact `Download` → `Hämta` candidate and consistent `hämtning` wording. The malformed generic `Download directory` candidate was rejected; `Hämtningskatalog` is used. No torrent entry supplied a stronger project-specific term.

Exact TM lookup across local Weblate, GNOME and Crowdin memories found 215 candidates for 62 source strings. Candidates were checked in UI context; uncertain suggestions were not accepted automatically.
