# Appsemble / amersfoort-workspaces

Kontroll 2026-12-26. Komponenten har nederländska som källspråk och saknar svensk översättning. API anger filemask apps/werkplek-reservering/i18n/*.json och mall apps/werkplek-reservering/i18n/nl.json. Svensk statistik och fil svarar 404. Försök att skapa sv med komponentens translation-endpoint gav HTTP 403 med beskedet ”The monolingual base language file is invalid.” Ingen översättning skapades. Komponenten behöver en giltig monolingual basfil i Weblate innan svenska kan aktiveras.
