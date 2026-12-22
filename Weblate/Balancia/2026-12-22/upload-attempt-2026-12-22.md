# Balancia verified upload attempt — 2026-12-22

Attempted the complete, locally reviewed Swedish JSON through the Weblate API using `method=translate` and `conflicts=ignore`, so existing server translations would not be replaced. Weblate returned HTTP 403: `This translation is currently locked.` No file content was accepted.

Fresh API postflight: component `locked=true`, `auto_lock_error=true`; Swedish translation remains 1,828/3,656 (50%), 0 fuzzy, 23 failing checks, with last server change 2026-12-02. The complete local file remains validated and archived as `sv-working-after-0042.json` (SHA-256 `e010ff282318b7c4781150efc76671544d17bbd322f9a1cc8d91c45255534017`).

Blocker: a Weblate maintainer must resolve the component repository rebase conflict and unlock `messages`. No retry is useful while the API continues to report this lock.
