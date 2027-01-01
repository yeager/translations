# Hypha full-file upload

The current Weblate export was compared with the local candidate. The uploaded PO retained 2,242 live entries and changed only four activity messages. Two newer source strings were absent from Weblate and could not be uploaded to matching units.

The file was uploaded using the suggestion method. Weblate returned HTTP 202 and its task completed with zero accepted updates. The four previously submitted suggestions were verified separately through the suggestions API. No accepted translations were changed.

The full-file format check passed. L10n-lint reported one missing translation for “Verify Email” and 42 warnings. The source-sync review found that this spelling is absent from the current upstream source, although it remains in the Weblate export. It was left unchanged pending source synchronization. The other language tools ran on the full Swedish text. Terminology and translation-memory checks cover the four activity messages.

The upload script defaults to preparation. Passing --submit performs another upload.
