# Swedish Translation Memory

## Svenska

Detta översättningsminne innehåller engelska–svenska översättningspar från
FOSS-projekt. Använd det för förslag, aldrig som ensamt facit. Kontrollera varje
träff mot aktuell källtext och gränssnittskontext med l10n-lint, svlang,
hunspell-sv och swedish-foss-terminology.

### Användning

```bash
msgmerge --compendium sv-gnome.po --compendium sv-kde.po my-file.po my-file.pot -o filled.po
```

Bevara platshållare, taggar, snabbtangenter och radbrytningar exakt. Tillämpa
svensk skrivpolicy på förslaget: ingen komma omedelbart före `och`, svenska
citattecken, `…`, korrekt procentformat, siffergruppering och tankstreck i
intervall. Text före `|` i en Crowdin-sträng är kontextmetadata och får inte
visas i översättningen. Bedöm alltid betydelse, stilnivå och terminologi rad
för rad.

## GNOME catalog review, 2026-11-30

gedit `main/po` was reviewed line by line against the latest 574-entry POT (2026-11-29) and current upstream source. Two empty strings were translated and 136 existing translations were corrected, including both fuzzy entries; the local result is 574/0/0. `msgcmp`, `msgfmt --check --check-format`, placeholder/markup/accelerator checks and Hunspell-SV passed. `l10n-lint` reports no errors and one documented Swedish plural exception (`dokument` is invariant). The reviewed catalog is archived in `translations/GNOME-granskning/gedit/main/po/`; it has not been submitted to GNOME. The TM import added 109 pairs, updated 272 pairs and added 13 plural units. Repository validation passed: 144,861 GNOME PO entries, 145,652 GNOME TMX units, 889,797 PO entries across exports and 769,000 unique pairs.

## GNOME catalog review, 2026-11-29

GNOME Boxes `main/help` was compared with the current 233-message POT and reviewed line by line. The local catalog now has 233 translated messages, no fuzzy entries and no empty entries; 148 existing translations were corrected. GNOME activity still reports one fuzzy entry, so the reviewed file remains local and has not been submitted. The GNOME archive includes the source PO, latest POT, reviewed PO, unified diff and validation report.

The GNOME TM importer now applies 30 reviewed gnome-51 Sudoku translations to matching `main` entries so later imports do not restore older, incorrect terminology. The reviewed GNOME terminology list uses **insticksmodul** for *plugin* and **virtuell maskin** for a GNOME Boxes virtual machine.

## Calls `gnome-51` review, 2026-11-29

The 122-message Calls `gnome-51/po` catalog reused its freshly reviewed `main` catalog as the template. Only three branch differences needed review: the online account status was mistranslated as disconnected, and two modem-service statuses were aligned with the reviewed terminology. The full catalog remains 122/122 translated with no fuzzy entries. The original, reviewed file, POT, diff and validation report are archived in `translations/GNOME-granskning/calls/gnome-51/po/`.

## English reference

**777 900 unique English–Swedish translation pairs** in 17 ecosystem exports
(900 797 entries before deduplicating across ecosystems). These counts describe
the files currently shipped in this repository, including the latest reviewed
GNOME and Translation Project updates.

## GNOME terminology update, 2026-11-28

WirePlumber master was reviewed against the latest 61-string POT: four new Swedish entries and 33 corrected existing translations; all seven fuzzy entries were resolved. The review is archived in `GNOME-granskning/wireplumber/master/po/`. This refresh yielded no additional unique pairs (the strings were already represented in the TM); repository totals remain 137,111 GNOME PO entries and 762,750 unique pairs.


The GNOME TM was refreshed from the reviewed archive after a full 72-string review of GNOME Music help on gnome-51. Thirty-one existing translations were corrected; no new translations were needed, and the catalog is complete and fuzzy-free. A 128-string review of the gnome-51 UI then corrected seven existing translations, reusing the recently reviewed 123-key `main` catalog and separately checking five branch-specific keys. The review archive includes the original PO, latest POT, reviewed PO, diff and validation report. The refresh also incorporates the GIMP Help terminology correction and complete latest-POT review of the glossary. `Bucket Fill` uses **Fyll** as the UI label and
**fyllnadsverktyg** in Swedish prose. The terminology correction covers 29
entries across five current master and gimp-help-3-0 catalogs (15 unique source
strings). The Loupe Help review added 66 GNOME TM entries; the 78-string catalog
also includes 11 unchanged image references and existing pairs. The exported
GNOME TM now contains 144 533 PO entries and 145 307 TMX translation units, and passes the repository validator. The latest
GIMP Help glossary added 253 completed translations and corrected four existing
pairs; all 342 translatable entries are present, with 18 unused image metadata
markers intentionally left blank. The latest GIMP plug-in catalog completed 149
fuzzy or empty translations and corrected six existing pairs. GIMP Help
menus~colors~map added 138 completed source entries; 18 unused image markers
remain blank in its archive. The GIMP Help `menus~colors~components` review added
111 translations and updated 13 fuzzy entries against the latest POT; 26 unused
image metadata entries remain blank. The GIMP Help `menus~file` review filled
171 previously empty translations, cleared 29 fuzzy entries and synchronized
seven image references against the latest POT. The 58-string Disk Mounter Help review corrected 25 existing Swedish translations. The 82-string CPU Frequency Scaling Monitor Help review corrected 47 existing strings and updated the GNOME-specific frequency-governor terminology. The complete latest-POT reviews of GNOME Applets `accessx-status` and `charpick` corrected 20 and 32 existing translations respectively; the terminology list was extended for the Character Palette. The 73-string Netspeed help review corrected 25 existing strings and updated network and traffic terminology. The 32-string phodav catalog added nine translations, corrected sixteen existing strings, resolved five fuzzy entries, and translated the SIZE, CERT and KEY metavariables. The latest-POT libipuz review added eight translations and corrected six existing direction labels. The d-spy catalog added seven translations and corrected seven existing strings, including D-Bus property operations. Sushi completed the last untranslated GNOME-project string, and its preview terminology was standardized. Metronome’s rhythm instructions and tempo keywords were reviewed and the missing contributor credit was filled. The Decoder catalog translated its missing folder action and standardized the Swedish app name **Avkodare** and QR-code terminology. The oo7 catalog corrected the old/new keyring-password prompts and resolved both fuzzy translations. The libsoup catalog corrected the stale “Invalid chunk size” translation and completed two missing messages. WirePlumber’s latest POT was reviewed; audio-stream terminology was corrected and the read-only Damned Lies / merge-request requirement recorded. The one p11-kit fuzzy string was translated; Damned Lies is also read-only for that module. The GNOME Help site catalog added twelve translations and corrected sixteen existing strings, and its vocabulary was added to the GNOME TM. Deja Dup Help `main/help` was checked against the latest POT: 53 existing active translations were corrected; all 120 active messages are complete (113 obsolete entries remain in the PO file) and the upload was verified against the merged Damned Lies file. The gtk-vnc `master/po` catalog then had all three active strings reviewed and corrected; the complete upload was verified against Damned Lies. The two-string Tracker Miner chat-log catalog corrected `Chat logs miner` to **Chattloggsindexerare**; Damned Lies offers no workflow actions, so its complete review remains local and the blocker is recorded in the archive. Polkit’s fuzzy “Action ID” error was corrected and the read-only Damned Lies status documented. Showtime’s two fuzzy playback-speed entries were fixed, and Swedish wording for codecs, timestamps and volume controls was improved. The GNOME Maps `main` catalog was radgranskad against the latest POT on 2026-11-27: all 558 messages are translated and fuzzy-free; 16 new translations, 7 fuzzy entries resolved and 89 existing translations corrected. The module archive and current status report are in `translations/GNOME-granskning`. The Eartag `main` catalog was radgranskad against its latest POT: all 211 messages are complete and 48 existing translations were corrected. Audio-context entries keep `Publisher` → **Skivbolag** and `Compilation` → **Samlingsalbum** separate from the general TM meanings. The reviewed singular pairs updated the GNOME TM, including replacements for stale suggestions. GTK `main/po` was fully reviewed against its latest POT: 1 830/1 830 entries are complete, 22 translations were added and 188 existing translations corrected. The review was submitted to Damned Lies and archived with its original file, reviewed file, diff and validation report in `translations/GNOME-granskning/gtk/main/po`. The `at-spi2-core` `gnome-51/po` catalog was then checked against the same 176 source keys as its reviewed `main/po` counterpart; 46 existing translations were corrected, submitted to Damned Lies and archived with full verification. The GStreamer `main/po` catalog was reviewed against the latest 403-message POT; five translations were added, one fuzzy entry resolved and 200 existing translations corrected. The complete 403/0/0 catalog was submitted and verified against the merged Damned Lies file. Its terminology was added to the GNOME list and TM. The gedit-latex `master/po` catalog was then reviewed against its latest 211-message POT; 35 existing translations were corrected, and the complete 211/0/0 file was submitted and verified. LaTeX terminology was added to the GNOME list and the TM was refreshed from the review. Sound Juicer `master/po` was then reviewed against its latest 224-message POT; 70 existing entries were corrected, including the invariant singular/plural Swedish form `Katalognummer`. The complete 224/0/0 catalog was submitted and verified against the merged Damned Lies file. CD-ripping, GStreamer and music-metadata terminology was added to the GNOME list and TM. Evolution RSS `master/po` was then fully reviewed against the available POT: 96 existing translations were corrected and all 225 messages are complete. Damned Lies offered no workflow actions and rejected the reservation with HTTP 403, so this catalog remains locally complete and is listed as blocked from submission in the GNOME report. Evolution MAPI `master/po` was then checked against the current 226-message POT; 49 existing translations were corrected, with no untranslated or fuzzy entries. Its Swedish MAPI, GAL, Kerberos and calendar-permission terminology was added to the GNOME list and TM. The API offered no workflow actions for this catalog either, so it also remains ready locally but not submitted. Health `master/po` was then reviewed against its latest 228-message POT: 47 existing translations were corrected and the complete file was uploaded to Damned Lies with the comment “Granskad och klar”. The API reports 228/0/0, and the downloaded merged PO matches the reviewed file exactly. Pika Backup Help `main/help` was reviewed against its latest 107-message POT; 58 existing translations were corrected, the complete file was submitted with “Granskad och klar”, and the merged upload matches exactly. GNOME Commander Help `main/help` was checked against POT and latest merged action 1581909: 15 existing translations were corrected across 3,117 messages. The complete update was uploaded with “Granskad och klar” and action 1582138 verified the merged 3,117/0/0 catalog. The context-specific TM entry for `Powered` was replaced with **Med enheter**. Storage, deduplication, background portal and shell-command terminology was added to the GNOME glossary and TM. A further GIMP Help `dialogs` batch reviewed 20 Quick Mask and dialog-activation strings (14 new translations, 6 fuzzy corrections); 13 new singular pairs entered the GNOME TM, while 7 already had matching pairs. The component remains in progress with 2,030 user-facing strings and 62 unused image metadata markers left. The next `dialogs` batch reviewed 28 window-management and focus strings (21 new translations, 7 fuzzy corrections); 4 pairs were added to the TM, 13 existing pairs updated and 11 already matched. The catalog still has 2,009 user-facing strings and 62 unused image metadata markers remaining. Batch 10 reviewed 22 Toolbox and tool-group strings (19 new translations, 3 fuzzy fixes); 9 TM pairs were added, 7 updated and 6 already matched. The catalog now has 1,971 user-facing strings plus 62 untranslated image metadata markers remaining. Batch 11 reviewed 24 tool-options, scaling, interpolation and shared-paint-options entries (19 new translations, 5 fuzzy entries reviewed and 4 corrected); 7 pairs were added to the TM, 5 updated and 12 already matched. Batch lint reported 0 errors and 0 warnings, with no Hunspell or structural markup/placeholder findings.

The GNOME a11y terminology review corrected 14 Accerciser strings, 23 AT-SPI strings shared by `main` and `gnome-51`, one GTK warning label, one GNOME Maps label, and a GNOME Control Center keyword list. The TM now uses **hjälpmedel** for accessibility support, **hjälpmedelsroll** for accessible role, and **hjälpmedelsobjekt** for accessible objects. The Control Center keyword pair was corrected in the TM; the other pairs already matched. No entries were added.

The GNOME term refresh on 2026-11-29 replaces incorrect translations of `plugin` with `insticksmodul` and preserves component-specific variants. It uses `kodek` for the singular `codec` and `kodekar` for the plural; for example, “add-on codecs” is `tilläggskodekar` and “Codecs page” is `Sida om kodekar`.

The refreshed TM also includes five post-upload Ptyxis corrections, including the reviewed Swedish wording **Profilen ”%s” togs bort** for `Removed profile “%s”`, the post-upload GNOME Text Editor metavariable correction, and the Rygel correction `ill-formed response string` → `felaktigt formaterad svarssträng`. The latest Rygel TM pair replaces the earlier, misleading `otydlig svarssträng` suggestion.

GNOME Firmware, Ptyxis and GNOME Text Editor were uploaded and verified on Damned Lies on 2026-11-27. Rygel's previous version was uploaded on 2026-11-23; two later quality corrections remain local and are queued for submission.

On 2026-11-30, `d-spy/gnome-51/po` was reviewed line by line against its latest POT and upstream source: 68 entries checked, three existing translations corrected, and no untranslated or fuzzy entries. The reviewed source was imported into the GNOME TM. The import added four unique GNOME pairs and updated 173 existing reviewed pairs across the archived catalogs. `msgcmp`, `msgfmt`, l10n-lint, Hunspell-SV and structural checks pass; no GNOME upload was made.

The current GNOME TM validates with 144 739 PO entries and 145 517 TMX units. The full exports contain 889 675 PO entries and 768 898 unique pairs.

## Translation Project review update, 2026-09-23

The Translation Project export now contains 117 723 active, context-free singular
pairs. The review individually read 126 157 of 127 367 active source entries.
The remaining 1 210 entries are the explicitly excluded Wastesedge domain, which
has had no release for many years. It has not been represented as reviewed.

The update imports 33 484 verified source/previous-target/revised-target matches
into both `sv-tp.po` and `sv-tp.tmx`. It deliberately leaves out 184 plural
corrections, because this context-free singular compendium cannot preserve their
plural identity safely. [TP-REVIEW.md](TP-REVIEW.md) and the
[2026-09-23 audit](reviews/tp-2026-09-23.json) document the source baseline,
selection and exact output digests.

Every export remains a translation suggestion to be checked in its destination
context. All 17 PO files and 16 corresponding TMX files are checked in CI for
gettext validity, XML safety, format agreement and statistics consistency.

## Contents

| Ecosystem | Pairs in export | TMX | PO compendium |
|-----------|------------------:|-----|---------------|
| GNOME | 144 739 | [sv-gnome.tmx](sv-gnome.tmx) | [sv-gnome.po](sv-gnome.po) |
| KDE | 35 507 | [sv-kde.tmx](sv-kde.tmx) | [sv-kde.po](sv-kde.po) |
| Mozilla | 19 293 | [sv-mozilla.tmx](sv-mozilla.tmx) | [sv-mozilla.po](sv-mozilla.po) |
| Ubuntu | 50 525 | [sv-ubuntu.tmx](sv-ubuntu.tmx) | [sv-ubuntu.po](sv-ubuntu.po) |
| Fedora | 14 881 | [sv-fedora.tmx](sv-fedora.tmx) | [sv-fedora.po](sv-fedora.po) |
| LibreOffice | 44 495 | [sv-libreoffice.tmx](sv-libreoffice.tmx) | [sv-libreoffice.po](sv-libreoffice.po) |
| Xfce | 3 182 | [sv-xfce.tmx](sv-xfce.tmx) | [sv-xfce.po](sv-xfce.po) |
| Translation Project | 117 723 | [sv-tp.tmx](sv-tp.tmx) | [sv-tp.po](sv-tp.po) |
| Transifex | 227 083 | — | [sv-transifex.po](sv-transifex.po) |
| Crowdin | 1 918 | [sv-crowdin.tmx](sv-crowdin.tmx) | [sv-crowdin.po](sv-crowdin.po) |
| Discourse (Crowdin) | 10 948 | [sv-discourse.tmx](sv-discourse.tmx) | [sv-discourse.po](sv-discourse.po) |
| Weblate | 38 672 | [sv-weblate.tmx](sv-weblate.tmx) | [sv-weblate.po](sv-weblate.po) |
| Blender | 75 674 | [sv-blender.tmx](sv-blender.tmx) | [sv-blender.po](sv-blender.po) |
| Inkscape | 16 733 | [sv-inkscape.tmx](sv-inkscape.tmx) | [sv-inkscape.po](sv-inkscape.po) |
| Stellarium | 44 409 | [sv-stellarium.tmx](sv-stellarium.tmx) | [sv-stellarium.po](sv-stellarium.po) |
| QGIS | 39 685 | [sv-qgis.tmx](sv-qgis.tmx) | [sv-qgis.po](sv-qgis.po) |
| ScummVM | 15 156 | [sv-scummvm.tmx](sv-scummvm.tmx) | [sv-scummvm.po](sv-scummvm.po) |

The Discourse TM was built from current Crowdin API snapshots for all 93 projects and 94 active branches (2026-11-30). It contains 10 948 nonempty translations not marked as machine pretranslations; machine pretranslations (8 213), translation records for hidden/duplicate strings (9 011), empty forms (556), and four newline or placeholder mismatches are excluded. Each TMX unit retains component, branch, string, translation and QA-status metadata. The export includes 9 508 QA-passed and 1 440 QA-failed suggestions; QA status is not approval status, and failed-QA entries must be checked before reuse. The translation listing does not provide approval state; all entries remain unapproved suggestions for memory purposes. Full selection counts are in [discourse-manifest.json](discourse-manifest.json); the reproducible export script is [scripts/export_discourse_crowdin.py](scripts/export_discourse_crowdin.py).

The Fedora memory includes reviewed libvirt strings and 319 distinct sources from the libosinfo project review. Conflicting meanings are kept in component-scoped entries; three incorrect RNG translations were corrected.

The former README described different collection-wide counts and a
`sv-complete.po` that is not present in this repository. Use the ecosystem
files above. [stats.json](stats.json) contains counts verified from the exports.

## Review with the companion tools

The translation memory provides suggestions, not authoritative translations.
Check every match against source text and the current interface context with
[l10n-lint](https://github.com/yeager/l10n-lint),
[svlang](https://github.com/yeager/svlang),
[hunspell-sv](https://github.com/yeager/hunspell-sv) and
[swedish-foss-terminology](https://github.com/yeager/swedish-foss-terminology).
Preserve placeholders, tags, shortcuts and line breaks exactly as in source.

Apply the Swedish style policy to suggestions: no comma directly before `och`,
Swedish quotation marks, the ellipsis character `…`, correct percent formatting,
digit grouping and an en dash in ranges. Rules are automated where safe;
meaning, register and domain terminology still require line-by-line review.
Text before `|` in a Crowdin string is context metadata and must not occur in
visible translation.

## Usage

Use a PO compendium with GNU gettext:

```bash
msgmerge --compendium sv-gnome.po --compendium sv-kde.po my-file.po my-file.pot -o filled.po
```

Look up a translation with Python. GNOME entries may have a message context, so
include it in the key when one is available:

```python
import polib

tm = {(e.msgctxt, e.msgid): e.msgstr
      for e in polib.pofile('sv-gnome.po').translated_entries()}
print(tm.get(('menu', 'Save')))
```

TMX files can be imported into CAT tools. All 16 TMX exports contain the same
source/target pairs as their corresponding PO exports. Transifex is PO-only.

The GNOME PO export preserves message contexts. The TMX exports preserve project
provenance but not message contexts or plural identities. Treat matches as
translation suggestions and review them in their destination context. Agreement
between export formats is not a linguistic quality guarantee.

## Export repairs and control characters

Carriage returns are escaped as `\r` in PO and `&#13;` in TMX. This prevents
Python PO readers from splitting strings and XML readers from changing CR to LF.
Six Transifex translations were given the final newline required by their source
strings so the compendium passes `msgfmt --check`.

The TP and Ubuntu memories include five pairs containing control characters
(U+0007, U+000B or U+001B) forbidden in XML 1.0. Their TMX segments now use
[TMX native-code placeholders](https://www.ttt.org/oscarStandards/tmx/tmx14b.html):
`<ph x="1" type="x-control">U+001B</ph>` represents one ESC character.
The `x` values pair corresponding occurrences within each translation unit.
All original control characters remain in the PO files. Use PO for consumers
that need those bytes directly; CAT tools must preserve the placeholders.
The validator decodes this documented representation before comparing pairs.

## Validation

Requires Python 3.10+ and GNU gettext (`msgfmt`).

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m pytest -q
python3 scripts/validate.py
```

Validation runs gettext checks, parses every PO/TMX file, rejects duplicate
sources and invalid language pairs, compares the complete contents between
formats, and checks `stats.json`. After an intentional data update, regenerate
counts with `python3 scripts/validate.py --write-stats`.
GitHub Actions runs these checks on pushes and pull requests.

### Home Assistant Core Lokalise provenance

The checked-in Home Assistant Core canonical TMX is intentionally validated
separately because it is a context-preserving Lokalise review ledger rather
than a PO compendium. Check its XML structure, language variants, source
provenance and review status with:

```bash
python3 scripts/validate_home_assistant_core_tmx.py \
  Home-Assistant/sv-home-assistant-core-lokalise-verified-20261120-canonical.tmx
```

Older entries can use their full source key as `tuid`; entries read back
through the Lokalise API use `lokalise:<translation-id>`. The default command
reports both styles. Once every older entry has been uniquely reconciled via
the API, use `--require-lokalise-ids` as the migration gate. Do not replace a
legacy key with an inferred ID.

## Sources and reuse

The collection draws on GNOME, KDE, Mozilla, Ubuntu, Fedora, LibreOffice,
Translation Project, Transifex, Weblate, Blender, Inkscape, Stellarium, QGIS
and ScummVM translations. Project references are included in the exports.

License: CC BY 4.0.

Related: [Swedish FOSS Terminology](https://github.com/yeager/swedish-foss-terminology), [Computer Swedens IT-ord](https://it-ord.computersweden.se/)
and [svlang](https://github.com/yeager/svlang).

## Review-derived project memories

Project-specific reviewed data and context-preserving PO/TMX exports are documented in [reviewed/README.md](reviewed/README.md). These supplement the ecosystem exports and retain original contexts, plural identities and review evidence.


Resources main/po was reviewed against the latest 395-entry POT on 2026-11-28: 1 new translation and 28 existing translations corrected. The resulting catalog is complete and fuzzy-free; its reviewed singular pairs are included in the GNOME TM. The latest import from 386 completed current-branch GNOME reviews applied 106 new and 4,477 updated pairs, including Papers main/po.

The Quadrapassel `gnome-51` review covered all 103 current POT strings, corrected 48 existing translations and added six new unique pairs to the GNOME TM. The current TM validates with 144 533 GNOME PO entries and 768 766 unique pairs across all exports.

GNOME Terminal `master/po` was re-reviewed against its current 506-entry POT on 2026-11-28. The stale local 2023 catalog was replaced: 34 strings were translated, 91 fuzzy entries reviewed (85 corrected and six confirmed), and 143 other existing translations corrected. All 506 entries are now complete and fuzzy-free. The current GNOME TM validates with 144 533 GNOME PO entries and 768 766 unique pairs across all exports.

WebKitGTK `main/po` was reviewed against its latest 517-entry POT on 2026-11-28. One fuzzy translation was corrected, 169 additional strings were improved, and all 517 entries are complete. WebKit’s reviewed entries are now in the GNOME TM; the updated TM validates with 144 533 GNOME PO entries and 768 766 unique pairs across all exports.

Papers `main/po` was reviewed against its 493-entry POT on 2026-11-28. Three empty strings were translated, all 13 fuzzy entries were reviewed (12 corrected and one confirmed without a text change), and 95 other translations were corrected. The current TM validates with 144 533 GNOME PO entries and 768 766 unique pairs across all exports.
## GNOME a11y terminology update, 2026-11-28

The current GNOME Control Center search-keyword string was corrected in the TM: its 43 English keywords now align one-to-one with 43 Swedish values, and `Accessibility` in the assistive-technology sense uses `Hjälpmedel`. Other current candidates were checked against the latest POT: some matching entries were obsolete, GNOME Maps referred to physical access, and active GNOME Applets entries already used `hjälpmedel`. The correction updates an existing TM pair; overall entry and unique-pair totals are unchanged.

GNOME Help dialogs batch 12 (2026-11-28) reviewed 39 fuzzy translations against the current POT: all 39 were corrected, with no new empty strings translated. These reviewed terms and strings were imported into the GNOME TM (16 new unique pairs and 23 existing pairs updated). The current repository validates with 137,127 GNOME PO entries, 881,752 entries across exports and 762,767 unique pairs.


GNOME Help dialogs batch 13 (2026-11-28) translated 25 empty strings and corrected two fuzzy entries against the current POT. Placeholders and DocBook markup match; l10n-lint reports 0 errors and warnings. Hunspell exceptions (GEGL, ikonstorlekar) are documented. The progress TM import added 11 unique pairs and updated 13 existing pairs. Current totals: 137,138 GNOME PO entries, 881,763 entries across exports and 762,778 unique pairs.

GNOME Help dialogs batch 14 (2026-11-28) translated seven empty strings about network access and thumbnail preferences against the current POT. Placeholder/markup check and l10n-lint passed with no warnings; Hunspell reported no unknown terms. The batch adds no new unique TM pairs; reviewed entries are recorded in the progress manifest. Totals remain 137,138 GNOME PO entries and 762,778 unique pairs.

GNOME Help dialogs batch 15 (2026-11-28) added two reviewed translations about channel values and HTML color notation. The first follows the existing reviewed GNOME TM suggestion; the second preserves the `Hex` UI label and DocBook link. `l10n-lint` reported 0 errors/warnings, DocBook/placeholder comparison found 0 mismatches, and Hunspell only flagged the UI label `Hex` (documented in the GNOME review archive). TM validation passed; totals are 137,140 GNOME PO entries and 762,781 unique pairs.

GNOME Help dialogs batch 16 (2026-11-28) added 13 translations and corrected 3 fuzzy strings. The reviewed Swedish name for “Seamless Clone Tool” is now “Verktyget för sömlös kloning”, replacing the awkward prior TM form. Format checks and l10n-lint passed; Hunspell exceptions are documented in the GNOME review archive. TM totals: 137,144 GNOME PO entries and 762,785 unique pairs.


GNOME Maps `main/po` was updated from the latest 561-string POT on 2026-11-28: 18 empty strings translated, eight fuzzy entries corrected and 90 existing translations improved. Its reviewed singular pairs were added to the GNOME TM. The TM importer now preserves conflicting project translations under catalog-specific gettext contexts and includes plural pairs as context-scoped entries; TMX stores each plural form separately with its plural index. `scripts/validate.py` confirms 144,533 GNOME PO entries and 145,307 TMX units; all exports contain 889,469 PO entries and 890,243 TMX units, with 768,766 unique pairs.

GIMP Help `master/filters~map` is being updated against the latest 562-entry POT. Three individually reviewed batches added 71 strings; 271 visible strings and 85 image metadata entries remain. Batches 2–3 were added to the GNOME TM, including corrections of existing entries where context matched. No Damned Lies upload was made. Current TM validation reports 139,903 GNOME PO entries and 764,404 unique pairs.

GIMP Help `master/filters~map` now has six reviewed batches against the current 562-entry POT: 161 new strings, zero fuzzy entries, 181 visible untranslated strings, and 85 nontranslatable image metadata entries remaining. The six reviewed batches are in `reviews/gnome-progress/`; no GNOME submission was made. TM validation reports 139,973 GNOME PO entries and 764,471 unique pairs.

GIMP Help `master/filters~map` is complete locally against the 2026-11-28 POT: all 477 user strings translated, no fuzzy entries, and 85 source-marked image metadata entries left blank. Twelve reviewed batches and the completed 562-entry catalog are archived; no Damned Lies submission was made. GNOME TM now validates at 140,156 entries and 764,638 unique pairs.

GIMP Help `master/dialogs` batch 127 reviewed all 21 fuzzy strings in the Layers dialog against GIMP's `layer-dialog.xml` and `new-layer.xml` source. No source words were omitted; both links use the Swedish UI labels `Toningsrymd` and `Kompositrymd`. `l10n-lint` and markup/placeholder checks passed; Hunspell's `Toningsrymd` flag is documented in the GNOME review archive. This progress import added 4 unique GNOME pairs and updated 2 existing pairs. The reviewed catalog now has 2,594 translated entries, 507 fuzzy entries, and 244 visible untranslated entries (62 nontranslatable image metadata entries remain blank); no GNOME upload was made. TM validates at 141,108 GNOME entries, 886,044 entries across exports, and 765,581 unique pairs.

GIMP Help `master/dialogs` batch 128 reviewed five fuzzy entries against the current POT, help XML, and GIMP's `layers-commands.c`/`layers-actions.c` source. The code confirms that `Alpha to Selection` replaces the current selection, while `Add Alpha to Selection` adds to it. The batch added one new unique TM pair; all five source strings are tracked in `reviews/gnome-progress/`. Validation passed. TM totals: 141,109 GNOME PO entries, 886,045 entries across exports, and 765,582 unique pairs.

GIMP Help `master/dialogs` batch 129 reviewed 20 fuzzy channel dialog strings against the current POT, source XML, and GIMP channel action/command C files. The labels match current GIMP UI actions; selection operation terms distinguish adding, subtracting, and intersecting, while layer/channel menu actions are translated for the channel stack. Lint and markup checks passed; three correct Swedish terms were documented as Hunspell exceptions. TM validates with 141,118 GNOME PO entries, 886,054 entries across exports, and 765,590 unique pairs.

GIMP Help `master/dialogs` batch 130 reviewed the seven fuzzy channel context-menu strings against the help XML and C action labels. The reviewed strings preserve the proper link target, action names, and ellipsis; TM validation passed. Totals: 141,123 GNOME PO entries, 886,059 entries across exports, and 765,595 unique pairs.

GIMP Help `master/dialogs` batch 131 reviewed 15 fuzzy PDF/PostScript import strings. The batch used the current manual source plus the PDF/PostScript loader code; `Coloring` is translated as `Färgformat` because the code describes the option as the import color format. Lint and markup checks passed; two correct PostScript compounds are documented as Hunspell exceptions. TM validates with 141,132 GNOME PO entries, 886,068 entries across exports, and 765,605 unique pairs.

GIMP Help `master/dialogs` batch 132 reviewed 15 fuzzy brush dialog strings against the help XML, GIMP brush actions, and the theme-color preference description. It preserves every UI action, `quote`, `link`, and placeholder; lint and markup checks passed. Three correct Swedish compounds are documented as Hunspell exceptions. TM validates with 141,137 GNOME PO entries, 886,073 entries across exports, and 765,610 unique pairs.

GIMP Help `master/dialogs` batch 133 reviewed 12 fuzzy DDS export strings against the manual and `dds.c`/`mipmap.c`. The code confirms the transparency palette index and the three edge-sampling behaviors for mipmap filters. `Wrap mode` was added as context-specific `Kantläge`; existing TM variants for text wrapping remain separate. Lint and markup checks passed; Hunspell exceptions are documented in the archive. TM validates with 141,143 GNOME PO entries, 886,079 entries across exports, and 765,616 unique pairs.

GIMP Help `master/dialogs` batch 134 reviewed ten fuzzy histogram-dialog strings. The source XML and GIMP enum/widget code confirm the complete menu paths, red-channel label, and icon-backed TRC/histogram-scale labels. The Tab-menu sentence now includes the button click and Histogram item; markup and all five icon placeholders match the POT. `l10n-lint` and structural checks passed with no issues. Hunspell flagged `dockningsbar` and `flikmenyknappen`, documented as valid GIMP compounds. TM import added nine unique pairs; one pair was already present. Validation reports 141,152 GNOME entries, 886,088 total entries, and 765,625 unique pairs.

GIMP Help `master/dialogs` batch 135 reviewed every fuzzy or empty user-facing string in `buffers-dialog.xml`: 43 reviewed, 31 new translations, and 12 corrections. The source code and Swedish GIMP UI PO confirm the action names, the `Allmän buffert`/`Buffertmeny` terminology, and the destructive behavior of named Cut. The review preserved every menu step, key behavior, and DocBook tag. This import added 4 unique TM pairs and corrected 27 existing TM pairs; the three blank `@@image` records are source metadata. Validation reports 141,156 GNOME PO/TMX entries, 886,092 entries across exports, and 765,627 unique pairs.

### GNOME plugin-term sweep (2026-11-29)

A complete scan of reviewed `main`, `master`, and `gnome-51` catalogs in `translations/GNOME-granskning` found 49 existing translations in 23 catalogs that needed the consistent Swedish term **insticksmodul**. This includes earlier-reviewed catalogs and three additional findings in GIMP Help, GStreamer, and NetworkManager. `plugin` source IDs, filenames, command-line options, XML identifiers, and links were preserved.

The importer now also includes nonempty, nonfuzzy entries from `Behöver arbete` catalogs: a newer POT can add untranslated keys without invalidating the reviewed translations already in the archived PO file. Import run: 61 pairs added, 212 updated; 821 plural records skipped. No GNOME upload was made by this terminology sweep.

Validation: 18 locally complete catalogs passed `msgfmt --check`; five catalogs still have missing entries and were not checked with `msgfmt`. `l10n-lint` introduced no new findings compared with pre-correction snapshots. `msgcmp` reports only the deliberately blank, source-marked `@@image:` and `external ref=` metadata in two catalogs. Hunspell `sv_SE` was run; compound forms such as *insticksmodulens*, *redigeringsinsticksmodulen*, and *RTSP-insticksmodulen* are documented exceptions.

After import, the GNOME TM contains 143,303 PO/TMX records. The combined exports contain 888,239 PO records and 767,011 unique source/translation pairs. The reviewed-unit index contains 208,148 units and 208,893 segments.

The GNOME `gedit/main/help` catalog was reviewed against the 2026-11-29 POT: 3 new translations and 132 existing corrections across 389 entries. The resulting singular pairs were imported into the GNOME TM and verified with `msgfmt`, `msgcmp`, l10n-lint, Hunspell-SV-SE, and markup/placeholder checks. The local review and reports are stored in `translations/GNOME-granskning/gedit/main/help`; no GNOME upload was made.


GNOME TM plural-form refresh (2026-11-29): the importer now includes complete reviewed plural pairs from all 387 archived current-branch catalogs and individually reviewed batches. This run added 12 singular pairs, updated 254 reviewed translations and added 774 plural pairs. TMX exports each Swedish plural form as a separate translation unit with its gettext plural index. `msgfmt --check --check-format`, XML parsing, and repository validation pass. This also corrected GNOME Software codec terminology (`kodekar`, `tilläggskodekar`, `Sida om kodekar`) and preserved the exact source URL. No GNOME upload was made.

GNOME Control Center `main/po` was completed locally against the 2026-11-29 POT (2,172/0/0): 5 empty entries translated, 27 fuzzy entries completed, and 10 existing strings corrected. TM import added one singular and one plural pair, updated 217 reviewed translations, and refreshed 10 progress entries. Current GNOME TM exports contain 144,535 PO entries and 145,310 TMX translation units; all exports total 889,471 PO entries and 768,768 unique pairs. Validation passed; no GNOME upload was made.


On 2026-11-30, `swell-foop/main/help` was reviewed against the latest 72-entry POT and current upstream source. Twenty-two existing translations were corrected; no new strings were needed, and no fuzzy or untranslated entries remain. The original, reviewed PO, POT, unified diff, row audit and validation notes are archived in `translations/GNOME-granskning/swell-foop/main/help/`. The reviewed pairs were imported into the GNOME TM; no GNOME upload was made.


On 2026-11-30, endeavour/main/help was reviewed line by line against the latest 86-entry POT and upstream main: 46 existing translations corrected, no new strings needed, 0 fuzzy and 0 untranslated entries. msgcmp, msgfmt --check --check-format, l10n-lint, XML/markup and placeholder checks pass. Hunspell exceptions are recorded in the module report. The review is archived at translations/GNOME-granskning/endeavour/main/help/. TM import added 81 unique GNOME pairs and refreshed 176 existing reviewed translations across the archive. Upload is blocked because Damned Lies requires authentication and membership in the Swedish team.


On 2026-11-30, gnome-initial-setup/gnome-51/po was checked against its latest POT (144/0/0). Twenty translations were refreshed from the recently reviewed main branch for exact matching source keys; the branch-only “All done!” string was verified against the UI source. Validation passed, and the catalog is archived at translations/GNOME-granskning/gnome-initial-setup/gnome-51/po/. Import added six pairs to the GNOME compendium and updated 175 existing reviewed translations. Current GNOME exports validate with 144 723 PO entries and 145 498 TMX units; across all exports there are 889 659 PO entries and 768 891 unique pairs. Upload is blocked by Damned Lies team membership requirements.


On 2026-11-30, `gdm/gnome-51/po` was verified against the latest POT (118/0/0). Five existing translations were refreshed from the recently reviewed `main` catalog because every source key matched exactly. `msgfmt --check --check-format`, `msgcmp`, l10n-lint, placeholder/accelerator checks and Hunspell-SV passed; exceptions are documented in the module report. The source PO, reviewed PO, POT, diff and audit are archived in `translations/GNOME-granskning/gdm/gnome-51/po/`. The TM import added one distinct pair and updated 175 reviewed translations. Current GNOME exports contain 144 724 PO entries and 145 499 TMX units; all ecosystem exports contain 889 660 PO entries and 768 891 unique pairs. Damned Lies upload remains blocked by authentication and Swedish-team membership requirements.


On 2026-11-30, `papers/main/po` was reviewed against the latest 493-entry POT and upstream `main`: 3 new translations, 106 existing translations corrected, and all 13 fuzzy entries resolved. The reviewed catalog is 493/0/0 and is archived with its POT, diff, row audit and lint/Hunspell records in `translations/GNOME-granskning/papers/main/po/`. Importing it added 12 unique singular pairs and 3 plural pairs and updated 262 reviewed translations. The TM validates with 144 739 GNOME PO entries and 145 517 TMX units; all exports total 889 675 PO entries and 768 898 unique pairs. No GNOME upload was made under the active instruction.

On 2026-11-30, GIMP Help `master/dialogs` batch 195 reviewed 19 translatable entries against the current POT and upstream DocBook, plus one unchanged CSS code sample. No correction or new translation was needed. The 19 verified pairs are recorded in the review manifest; the TM already held each pair. Batch lint reported no errors; its sole warning concerns percent signs in the literal CSS sample. Full-catalog lint still has seven documented/pre-existing warnings. The current review has reached 2,824 of 3,172 translatable entries; 348 remain. No GNOME upload was made.

On 2026-11-30, GIMP Help `master/dialogs` batch 196 reviewed 20 XPM/XMC/XBM/WebP/TIM export strings against the latest POT and upstream `master` source. All existing translations were correct; no edits were required. Batch l10n-lint found no issues; the full catalog retains seven previously documented warnings. The pairs are in the review manifest, and no GNOME upload was made. This component now has 2,844 of 3,172 translatable entries line-reviewed; 328 remain.

On 2026-11-30, GIMP Help `master/dialogs` batch 197 reviewed 20 TIFF/TGA and coordinate strings against the latest POT and upstream source. One existing sentence was revised for natural Swedish; no new strings were needed. Batch lint and catalog checks pass; Hunspell exceptions are documented. The review is archived, included in the TM manifest, and was not submitted to GNOME. 2,864 of 3,172 translatable entries are now line-reviewed; 308 remain.

GIMP Help coverage was recalculated on 2026-11-30 by unique current-POT msgid instead of summing batch entry counts. The corrected coverage audit excludes image metadata and nontranslatable `no-wrap` code/identifier entries: 2,421/3,170 translatable strings reviewed; 749 remain. Batch 198 verified 20 fuzzy strings from current upstream sources and resolved their fuzzy status locally; no wording changes were required. Evidence and the remaining-key list are in `reviews/gnome-progress/gimp-help-master-dialogs-coverage-2026-11-30.json` and `reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json`.

On 2026-11-30, GIMP Help `master/dialogs` batch 199 reviewed 20 fuzzy PSD/PostScript/PNM/PNG-export strings against current upstream DocBook. One translation was clarified to specify that the comment appears in the Image Properties dialog; 20 fuzzy statuses were reviewed and resolved locally. Coverage is measured by unique current-POT msgid: 2,441/3,170 reviewed, 729 remain. The corrected audit and exact remaining-key list are archived with the module. No GNOME upload was made.

On 2026-11-30, GIMP Help `master/dialogs` batch 200 reviewed 20 fuzzy strings for Alias Pix, PFM, PDF, PCX, Pattern, OpenRaster, MNG and JPEG XL against current upstream DocBook. All translations were correct; no text changes were needed. Twenty fuzzy statuses were verified and resolved locally. The unique-key coverage audit now records 2,461/3,170 reviewed entries, with 709 remaining. No GNOME upload was made.
