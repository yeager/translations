# F-Droid – ombaserat aktiveringsförslag för svenska

[MR 1688](https://gitlab.com/fdroid/fdroid-website/-/merge_requests/1688) är fortfarande ett utkast med en äldre förälder. Kandidaten i refs.json bygger på aktuell master vid kontrollen. Den lägger enbart till sv i languages. YAML och ändringens omfattning kontrollerades. Committen finns lokalt under refs/codex/fdroid-mr1688-rebased.

Push med force-with-lease till användarens befintliga MR-gren nekades eftersom GitLab kräver autentisering. Den tillgängliga webbläsarsessionen visade inloggningssidan. MR-grenen har inte uppdaterats. Projektets lanseringskrav och saknade svenska Weblate-komponenter kvarstår.

gitlab_ci_languages lämnades oförändrad. Den styr GitLabs begränsade språkbygge, medan fullständigt bygge använder languages. Tidigare Jekyll-test av svenska finns i fdroid-build-verified-20270101. Ingen produktionspublicering har verifierats.
