# GitLab – svensk Crowdin-granskning 2026-12-21

GitLab 19.7 släpptes 17 december 2026. [Utgåveinformation](https://about.gitlab.com/whats-new/).

| | Före | Efter |
|---|---:|---:|
| Översatta strängar | 37 780 / 37 879 | 37 879 / 37 879 |
| Översatta ord | 286 002 / 286 736 | 286 736 / 286 736 |
| QA-fel | 425 | 425 |

99 saknade strängar kompletterades med 111 former. Samtliga lästes tillbaka via API och matchade. Projektet och komponenten var aktiva utan arbetsflödeslås. Tidigare QA-fel kvarstår för separat granskning.

Formatkontroll med msgfmt, l10n-lint utan GTK, stavning, TBX och platshållarjämförelse genomfördes. Två varningar om kolon i platshållarnamn är falska positiva. Crowdin valideringsanrop gav inga rapporterade problem. Stavningsundantag dokumenteras i spelling-exceptions.md.
