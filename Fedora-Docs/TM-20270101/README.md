# Fedora Docs – svensk granskningsstatus

Källa är [Fedora Weblate](https://translate.fedoraproject.org/) via autentiserat API. Inventeringen gäller 98 projekt med prefixet fedora-docs-l10n-. Licens och källänk anges per TMX-post. Datum 2027-01-01.

## Resultat och kvarstående arbete

- 2134 unika projekt–källtext–måltext-par i TMX. 4 486 översatta enheter från 11 projekt. 225 skrivskyddade enheter uteslöts.
- 109 enheter rättade och verifierade via Weblate, inklusive automatiskt spridda rättningar. Se rättningsloggarna.
- l10n-lint rapporterar 0 fel och 117 varningar. lint-triage.json beskriver varningarna. 70 gäller samma URL-mål med olika AsciiDoc-tolkning och 22 gäller svenska månadsnamn eller inledande länkar.
- svlang markerar 66 textpar. Hunspell-listan innehåller även namn, kod och engelska källfragment. swedish-tm gav 42 alternativa träffar och terminologibanken 252 exakta källtermsträffar.
- Fullständig manuell radgranskning och komplettering av saknade komponentöversättningar återstår. Sökningen omfattar befintliga svenska enheter och räknar inte alla källtexter utan svensk komponent. TMX är ett importerat minne med automatiska kontroller.
- qa.po innehåller textparen. qa-findings.jsonl och lint.json innehåller råa kontrollresultat. Rättningsloggarna dokumenterar genomförda ändringar. weblate-source.zip innehåller API-underlaget.

## Projektstatus

| Projekt | Översatta enheter | Skrivskyddade | Status |
|---|---:|---:|---|
| fedora-docs-l10n-docs | 52 | 6 | Automatiskt kontrollerat, manuell granskning återstår |
| fedora-docs-l10n-project | 526 | 8 | Automatiskt kontrollerat, manuell granskning återstår |
| fedora-docs-l10n-council | 1046 | 2 | Automatiskt kontrollerat, manuell granskning återstår |
| fedora-docs-l10n-badges | 0 | 1 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-ci | 0 | 1 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-commops | 0 | 4 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-containers | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-cpe | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-diversity-inclusion | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-engineering | 30 | 0 | Automatiskt kontrollerat, manuell granskning återstår |
| fedora-docs-l10n-fedora | 2777 | 1 | Automatiskt kontrollerat, manuell granskning återstår |
| fedora-docs-l10n-fedora-coreos | 0 | 7 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-fedora-docs | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-fedora-join | 0 | 3 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-fedora-magazine | 0 | 2 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-fedora-release-notes | 0 | 15 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-fesco | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-flatpak | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-iot | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-java-packaging-howto | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-mentored-projects | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-mindshare | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-mindshare-committee | 0 | 3 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-minimization | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-modularity | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-neurofedora | 0 | 1 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-packaging-guidelines | 0 | 34 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-program_management | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-qa-docs | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-quick-docs | 0 | 33 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-rawhide-gating | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-remix-building | 3 | 0 | Automatiskt kontrollerat, manuell granskning återstår |
| fedora-docs-l10n-websites | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-asciidoc-keywords | 16 | 0 | Automatiskt kontrollerat, manuell granskning återstår |
| fedora-docs-l10n-package-maintainers | 0 | 1 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-commops-teams | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-commops-outreach-badges | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-commops-design-assets | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-fedora-asahi-remix | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-eln | 0 | 1 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-atomic-desktops | 0 | 40 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-beginners-guide | 0 | 36 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-community | 0 | 2 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-minimal | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-iot-wg | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-discussion-forum-guidelines-and-rules | 0 | 1 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-dei-outreachy | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-dei-archive | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-dei-event-checklist | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-dei-events | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-dei-roles | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-dei-resources | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-spins-labs | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-arm-sbc | 5 | 0 | Automatiskt kontrollerat, manuell granskning återstår |
| fedora-docs-l10n-security | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-legal | 0 | 1 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-cloud | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-robotics-sig | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-community-participate | 8 | 0 | Automatiskt kontrollerat, manuell granskning återstår |
| fedora-docs-l10n-reproducible-builds | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-design | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-ai | 0 | 1 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-kde | 0 | 9 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-forge-documentation | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-marketing | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-commops-flock | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-commops-events | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-commops-analytics | 12 | 0 | Automatiskt kontrollerat, manuell granskning återstår |
| fedora-docs-l10n-commops-matrix | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-mentored-projects-handbooks | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-websites-rvmp | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-websites-engg | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-project-code-of-conduct | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-mindshare-committee-policy | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-mindshare-committee-events | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-operations | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-releases | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-epel | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-a11y | 11 | 1 | Automatiskt kontrollerat, manuell granskning återstår |
| fedora-docs-l10n-i3 | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-fedora-accounts | 0 | 1 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-gaming | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-fedora-server | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-server-working-group | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-infra | 0 | 1 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-workstation-working-group | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-workstation-docs | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-defensive-coding | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-bootc | 0 | 7 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-infra-releng_misc_guide | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-infra-developer_guide | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-infra-join_guide | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-infra-sysadmin_guide | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-infra-release_guide | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-infra-sysadmin_sops | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-infra-howtos | 0 | 0 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-localization | 0 | 2 | Inga översatta enheter i urvalet |
| fedora-docs-l10n-fdwg | 0 | 0 | Inga översatta enheter i urvalet |
