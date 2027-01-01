# Peach interface spacing proposals

Eighteen Swedish strings differ from the English UI fragments in leading or
trailing whitespace. Source inspection confirms that several are joined to
adjacent text. The proposed changes are recorded in changes.json.

Full-file uploads and readbacks did not retain the spaces. A direct unit edit
also did not retain a space. Weblate's trailing/leading whitespace autofix
uses the Chinese source. Attempting to set the translation flag
ignore-end-space returned HTTP 403 (no permission to edit string flags).
No flag was changed. These proposals remain pending and are not confirmed live.

The focused language, spelling, terminology, translation memory and format
checks ran. readback.json records the failed full-file verification.
