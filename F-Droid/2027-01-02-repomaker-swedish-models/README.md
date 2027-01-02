# RepoMaker Swedish model translations

Based on upstream dce3a3b062598b534ca9fec82f64ddf80170fd2a. Adds Swedish to the modeltranslation language configuration, a Django-generated migration for app and remote-app fields, and two regression tests.

Django 4.2.30 applied the migration to a fresh isolated SQLite database. A migration dry run reported no further changes. Both focused tests passed using the migrated database, including saving and selecting Swedish text.

System checks require apksigner, jarsigner, keytool and rclone, which are missing on this host. Migration generation and application used --skip-checks for those external-tool checks. The full application suite was not run.

This patch enables model fields only. Swedish Django and JavaScript translation catalogs remain separate drafts awaiting Weblate target creation. GitLab was signed out, so no merge request was opened.
