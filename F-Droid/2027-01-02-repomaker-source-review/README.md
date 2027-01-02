# F-Droid Repo Maker source extraction review

At GitLab commit dce3a3b062598b534ca9fec82f64ddf80170fd2a, Django 4.2.30
makemessages extracted 293 Django strings and 15 JavaScript strings.
The checked-in POT files still contain 224 and 65 entries. The Django
extraction adds 71 keys and drops two older keys. The JavaScript extraction
contains no new keys and omits 50 older keys.

The source-aligned Swedish Django draft translates the 71 new entries and
retains matching existing translations. The source-aligned JavaScript draft
retains the 15 extracted entries. The prior drafts remain available for the
current Weblate catalog. Extraction ran in a disposable checkout without
the project's full runtime dependencies, using the Django command directly.

Run build.py to regenerate the drafts from the included source snapshots.
Msgfmt, placeholder/markup checks, l10n-lint, svlang, Hunspell Swedish,
Swedish TM and Swedish FOSS Terminology were run. Focused lint found no
errors or warnings. Terminology matches and spelling suggestions require
manual judgment.

The source-aligned drafts have not been uploaded. Weblate's current source
keys still need reconciliation, and Swedish was not created for either
component at the last service check. The existing timer remains responsible
for the Weblate-aligned drafts. The project's modeltranslation language list
also excludes Swedish, which may affect translated app metadata. This
requires a separate source change and migration assessment.
