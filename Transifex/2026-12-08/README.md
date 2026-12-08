# Transifex svenskgranskning – inventering 2026-12-08

Inventering via Transifex API: 76 åtkomliga organisationer, 293 projekt, varav 241 har svenska aktiverat. Den aktuella resursinventeringen innehåller 225 projekt med resurser, 2 141 resurser och 788 619 strängar. API-statistiken visar 131 344 oöversatta strängar och 165 290 strängar markerade som granskade (efter att fyrtiosex projekt markerats som granskade; Nextcloud-biblioteket är språkgranskat men inte flaggat). `project-scope.csv` täcker nu alla projekt i resursinventeringen plus kända projekt utan svenska resurser.

Projekt som ska vänta eller hoppas över: Cataclysm-DDA; alla Python-dokumentationsprojekt; Shattered Pixel Dungeon; MATE; QGIS-dokumentationen. QGIS Desktop och QGIS Website är kvar i omfattningen. MuseScore Studio finns kvar; ingen separat handboksresurs ingår i denna inventering. GNOME L10n på Transifex ingår.

Transifex `reviewed`-statistik är bara serverns granskningsflagga, inte en fullständig kvalitetsbedömning. När en projektgranskning är färdig sparas radvisa kvitton och ändringar i respektive projektmapp. `project-scope.csv` listar projekt och pausstatus. Resursnivåns API-snapshot är uppdelad i `resource-status-01.csv` till `resource-status-06.csv`.


## Tidigare granskade poster verifierade via API

Dessa rader var redan markerade som granskade i Transifex och hade svenska översättningar. Live-API-data verifierades utan att upprepa granskningen: Azahar Emulator 2 488/2 488; l10n-lint 421/421; LinguaEdit 3 041/3 041; tp-lint 193/193. Totalt 6 143 rader, 0 tomma och 6 143 markerade granskade. Se `prior-reviewed-api-verification.json`.

## Tidigare radgranskning återanvänd utan dubbelarbete

- **Dwarf Fortress installer:** 39/39 aktuella API-rader matchar exakt poster i den tidigare granskade TMX-katalogen. Se `dfint-installer/review-summary.md`.
- **DFint package-build:** 32/32 aktuella API-rader matchar exakt tidigare granskade poster. API-flaggning som granskad nekades med HTTP 403. Se `dfint-package-build/review-summary.md`.
- **Deepin Boot Maker:** 93/93 live-API-rader matchar tidigare reviewed-and-read-back-TMX exakt. Granskningen återanvändes utan dubbelarbete. Se deepin-boot-maker/review-summary.md.
- **Deepin Device Formatter:** 23/23 tidigare granskade rader matchade API:t; fyra kontextfel rättades och återlästes. Transifex-granskningsflaggan nekades med HTTP 403. TMX korrigerades i yeager/swedish-tm på main. Se deepin-device-formatter/review-summary.md.
- **Deepin Voice Recorder:** 12/12 rader granskade lokalt; den tomma appbeskrivningen kompletterades och tre etiketter förbättrades. Transifex-projektet är arkiverat och API:t svarade 409 project_archived, så PO/TMX finns lokalt men är inte uppladdad. Se deepin-voice-recorder/review-summary.md.
- **Deepin Feedback (deepin-feedback-1):** 13/13 saknade rader översattes och granskades lokalt. API:t bekräftar att projektet är arkiverat, så ingen fjärrskrivning är möjlig. PO/TMX finns i lokal backup och TM-posterna är märkta opublicerade. Se deepin-feedback-1/review-summary.md.

## Genomförd granskning

- **Deepin Font Manager:** 201/201 poster radgranskade i fyra resurser; inga ändringar behövdes. Live-readback stämmer för alla poster. API-markering som granskad nekades med HTTP 403 eftersom kontot saknar granskarbehörighet. Se `deepin-font-manager/review-summary.md`.

- **SuperTux:** 2 418/2 418 rader radgranskade i 25 resurser, 210 översättningar ändrade och verifierade via Transifex API. API-markering som granskad nekades med HTTP 403 på grund av saknad granskningsbehörighet. Full export och ändringskvitto finns i `github/yeager/translations/SuperTux/current-sv-20261208/`.
- **Zigbee Manager:** 31/31 rader radgranskade, 8 översättningar förbättrade. API-readback bekräftar alla värden och granskningsflaggor. `msgfmt`, `l10n-lint` och `svlang` kontrollerade katalogen. Se `zigbee-manager/review-summary.md`.
- **VBA-M:** 1 245/1 245 rader radgranskade mot aktuell wxvbam-källkod; 395 unika strängar ändrade. Samtliga 458 API-uppdateringar verifierades via läsback. `l10n-lint`: 0 fel/0 varningar; `svlang`: 0 fynd. Granskningsflaggning nekades med HTTP 403. Se `vba-m/review-summary.md`.

- **Audacity 4:** Livekatalogen jämfördes mot arkiverat arbete; 90 avvikande värden granskades, 54 förbättrades och verifierades via API. Detta täcker avvikelserna, inte hela 4 147-radersresursen. Se `audacity4/review-summary.md`.

- **bareFTP:** 160/160 strängar översatta och markerade granskade. Av de 6 som saknade granskningsflagga rättades 5 och en behölls; exakt API-avläsning verifierade samtliga. Se `bareftp/review-summary.md` och `bareftp/bareftp-review-readback.json`.

- **waittimer:** 4/4 strängar granskade och markerade granskade; en instruktion rättad. Se `waittimer/review-summary.md` och `waittimer/waittimer-review-readback.json`.

- **TransitBuddy:** 6/6 strängar granskade och markerade granskade. Samtliga behölls; TM och högkonfidens termbank bekräftade termerna. Se `transitbuddy/review-summary.md` och `transitbuddy/transitbuddy-review-readback.json`.

- **SignBridge:** 13/13 strängar granskade och markerade granskade. Fem formuleringar förbättrades efter granskning av teckenspråkstolkningskontexten. Se `signbridge/review-summary.md` och `signbridge/signbridge-review-readback.json`.


- **Calamares:** 975/975 rader granskade över fyra resurser, 240 översättningar förbättrade. `l10n-lint`: 0 fel/0 varningar; `svlang`: 0 fynd. Alla ändringar verifierades via API; granskningsflagga nekades med HTTP 403. Se `calamares/review-summary.md`.

- **Cyberduck:** 1 233/1 233 rader kontrollerade mot den granskade novemberkatalogen. 2 nytillkomna tomma översättningar kompletterades och verifierades via API; tidigare 1 230 översättningar matchar arkivet. Se `cyberduck/review-summary.md`.

- **DDTP Translate:** 257/257 rader granskade, 71 översättningar förbättrade. API-värden och granskningsflaggor verifierade; backup finns i `ddtp-translate/review-summary.md`.
- **FreeIPA Manager:** 199/199 rader granskade, 32 översättningar förbättrade. API-värden och granskningsflaggor verifierade; backup finns i `freeipa-manager/review-summary.md`.
- **PacketLens:** 187/187 rader granskade, 18 översättningar förbättrade. API-värden och granskningsflaggor verifierade; backup finns i `packetlens/review-summary.md`.
- **PaintBrush:** 192/192 rader granskade, 17 översättningar förbättrade. API-värden och granskningsflaggor verifierade; backup finns i `paintbrush/review-summary.md`.

## Genomförd lokal granskning – opublicerad

- **Deepin Repair:** 143/143 strängar i två resurser radgranskade och översatta lokalt. Transifex-projektets API anger `archived=true` och avvisar skrivning med HTTP 409; den svenska texten är därför inte publicerad. Kvitton och PO/TMX finns i `deepin-repair/`.

## Genomförd lokal granskning – opublicerad

- **Deepin Phone Assistant:** 156/156 strängar i två resurser radgranskade och översatta lokalt. Transifex API anger `archived=true`; översättningarna är inte publicerade. Kvitton och PO/TMX finns i `deepin-phone-assistant/`.

## Pågående granskning

- **LMMS:** 578 rader har granskats hittills: 360/3 048 i huvudresursen och 205/205 på webbplatsen. Granskningen av huvudresursen fortsätter; dessutom har 13 upprepade rader i senare kontexter granskats och samordnats. Den arkiverade webbplatsresursen har 165 rader, varav tre saknar översättning och behöver granskas separat. Se `lmms/review-progress.md`.

## Manuell radgranskat i denna arbetsperiod

Totalt **11 411 rader** har kontrollerats manuellt: SuperTux 2 418; Zigbee Manager 31; VBA-M 1 245; Audacity 4: 90 avvikelser i den arkiverade katalogen; Calamares 975; Cyberduck 1 233; DDTP Translate 257; FreeIPA Manager 199; PacketLens 187; PaintBrush 192;  LMMS 578; bareFTP 6; waittimer 4; TransitBuddy 6; SignBridge 13; Nextcloud password confirmation library 8; ANPR Viewer 61; wifi-analyzer 13; Process Explorer 20; moodtracker 21; Log Viewer 23; Merge-o-Matic Viewer 21; Apt Changelog Viewer 24; Mentor Dashboard 24; NEW Queue Monitor 25; ReadAloud 25; MQTT Dashboard 24; Transition Tracker 25; Build Log Analyzer 26; Debian Installer Companion 29; Debian Policy Checker 31; Release Notes Editor 31; Firewall Manager 33; SleepCoach 39; VSDView 39; Signal Lantern 42; MediRemind 47; ClipKeeper 48; AsTeRICS Board Editor 48; Font Preview 33; L10n Preview 23; Language Pack Inspector 25; Locale Tester 37; Snap L10n 34; GitHub L10n 36; Regex Tester 43; Fedora L10n 39; makeBread 60; PO Review Board 50; MQTT Inspector 50; SimpleMail 43; PronounceIt 57; Ubuntu L10n 46; elementary L10n 44; GNOME L10n 54; L10n Glossary 62; TM Manager 62; Cert Watch 69; Desktop Editor 68; HA L10n 87; TTS Tester 77; ScummVM GTK 94; System Information 98; RPM Policy Checker 106; StoryMaker 107; OBD2 Viewer 112; svlang 121; Debconf Translation Manager 142; l10n-conv 158; Folio 159; po-translate-ai 159; Deepin Repair 143 och Deepin Phone Assistant 156 (lokalt granskade, ej publicerade); Deepin Device Formatter 4; Deepin Font Manager 201; Deepin Voice Recorder 12; Deepin Feedback (deepin-feedback-1) 13; Deepin Cloud Print 47 (lokalt granskade, ej publicerade); Deepin Graphics Driver Manager 54 (lokalt granskade, ej publicerade); Deepin Clone 5 (lokalt granskade, ej publicerade); Django People 2; django-contrib-comments 22; Nextcloud user documentation 15. `manual_reviewed_this_run` i `project-scope.csv` skiljer dessa granskningar från Transifex serverflaggor. Alla ändringar och radkvitton ligger i respektive projektmapp. Nextcloud-biblioteket är språkgranskat, men Transifex nekade flaggning med HTTP 403.

- **ANPR Viewer:** 61/61 strängar radgranskade, 19 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `anpr-viewer/review-summary.md` och `anpr-viewer/readback.json`.

- **wifi-analyzer:** 13/13 strängar radgranskade, 6 översättningar rättade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `wifi-analyzer/review-summary.md` och `wifi-analyzer/readback.json`.

- **Process Explorer:** 20/20 strängar radgranskade, 4 översättningar rättade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `process-explorer/review-summary.md` och `process-explorer/readback.json`.

- **moodtracker:** 21/21 strängar radgranskade, 9 översättningar rättade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `moodtracker/review-summary.md` och `moodtracker/readback.json`.

- **Log Viewer:** 23/23 strängar radgranskade, 5 översättningar rättade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `log-viewer/review-summary.md` och `log-viewer/readback.json`.

- **Merge-o-Matic Viewer:** 21/21 strängar radgranskade, 3 översättningar rättade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `merge-o-matic-viewer/review-summary.md` och `merge-o-matic-viewer/readback.json`.

- **Apt Changelog Viewer:** 24/24 strängar radgranskade, 5 översättningar rättade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `apt-changelog-viewer/review-summary.md` och `apt-changelog-viewer/readback.json`.

- **Mentor Dashboard:** 24/24 strängar radgranskade, 9 översättningar rättade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `mentor-dashboard/review-summary.md` och `mentor-dashboard/readback.json`.

- **NEW Queue Monitor:** 25/25 strängar radgranskade, 11 översättningar rättade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `new-queue-monitor/review-summary.md` och `new-queue-monitor/readback.json`.

- **ReadAloud:** 25/25 strängar radgranskade, 9 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `readaloud/review-summary.md` och `readaloud/readback.json`.

- **MQTT Dashboard:** 24/24 strängar radgranskade, 6 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `mqtt-dashboard/review-summary.md` och `mqtt-dashboard/readback.json`.

- **MQTT Dashboard:** 24/24 strängar radgranskade, 6 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `mqtt-dashboard/review-summary.md` och `mqtt-dashboard/readback.json`.

- **Transition Tracker:** 25/25 strängar radgranskade, 11 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `transition-tracker/review-summary.md` och `transition-tracker/readback.json`.

- **Build Log Analyzer:** 26/26 strängar radgranskade, 7 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `build-log-analyzer/review-summary.md` och `build-log-analyzer/readback.json`.

- **Debian Installer Companion:** 29/29 strängar radgranskade, 12 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `debian-installer-companion/review-summary.md` och `debian-installer-companion/readback.json`.

- **Debian Policy Checker:** 31/31 strängar radgranskade, 10 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `debian-policy-checker/review-summary.md` och `debian-policy-checker/readback.json`.

- **Release Notes Editor:** 31/31 strängar radgranskade, 8 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `release-notes-editor/review-summary.md` och `release-notes-editor/readback.json`.

- **Firewall Manager:** 33/33 strängar radgranskade, 9 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `firewall-manager/review-summary.md` och `firewall-manager/readback.json`.

- **SleepCoach:** 39/39 strängar radgranskade, 13 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `sleepcoach/review-summary.md` och `sleepcoach/readback.json`.

- **VSDView:** 39/39 strängar radgranskade, 8 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `vsdview/review-summary.md` och `vsdview/readback.json`.

- **Signal Lantern:** 42/42 strängar radgranskade, 11 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `signal-lantern/review-summary.md` och `signal-lantern/readback.json`.

- **MediRemind:** 47/47 strängar radgranskade, 18 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `mediremind/review-summary.md` och `mediremind/readback.json`.

- **ClipKeeper:** 48/48 strängar radgranskade, 15 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `clipkeeper/review-summary.md` och `clipkeeper/readback.json`.

- **AsTeRICS Board Editor:** 48/48 strängar radgranskade, 12 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `asterics-board-editor/review-summary.md` och `asterics-board-editor/readback.json`.

- **Font Preview:** 33/33 strängar radgranskade, 2 översättningar förbättrade. Granskningsflaggorna var redan satta och bekräftades på nytt. Se `font-preview/review-summary.md` och `font-preview/readback.json`.

- **L10n Preview:** 23/23 strängar radgranskade, 3 översättningar förbättrade. Granskningsflaggorna var redan satta och bekräftades på nytt. Se `l10n-preview/review-summary.md` och `l10n-preview/readback.json`.

- **Language Pack Inspector:** 25/25 strängar radgranskade, 1 översättning förbättrad. Granskningsflaggorna var redan satta och bekräftades på nytt. Se `langpack-inspector/review-summary.md` och `langpack-inspector/readback.json`.

- **Locale Tester:** 37/37 strängar radgranskade, 1 översättning förbättrad. Granskningsflaggorna var redan satta och bekräftades på nytt. Se `locale-tester/review-summary.md` och `locale-tester/readback.json`.

- **Snap L10n:** 34/34 strängar radgranskade, 3 översättningar förbättrade. Granskningsflaggorna var redan satta och bekräftades på nytt. Se `snap-l10n/review-summary.md` och `snap-l10n/readback.json`.

- **GitHub L10n:** 36/36 strängar radgranskade, 5 översättningar förbättrade. Granskningsflaggorna var redan satta och bekräftades på nytt. Se `github-l10n/review-summary.md` och `github-l10n/readback.json`.

- **Regex Tester:** 43/43 strängar radgranskade, 17 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Regexintervallet `[a-zA-Z0-9_]` återställdes. Se `regex-tester/review-summary.md` och `regex-tester/readback.json`.

- **Fedora L10n:** 39/39 strängar radgranskade, 6 översättningar förbättrade. Granskningsflaggorna var redan satta och bekräftades på nytt. Se `fedora-l10n/review-summary.md` och `fedora-l10n/readback.json`.

- **makeBread:** 60/60 strängar radgranskade, 11 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `makebread/review-summary.md` och `makebread/readback.json`.

- **PO Review Board:** 50/50 strängar radgranskade, 12 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `po-review-board/review-summary.md` och `po-review-board/readback.json`.

- **MQTT Inspector:** 50/50 strängar radgranskade, 9 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `mqtt-inspector/review-summary.md` och `mqtt-inspector/readback.json`.

- **SimpleMail:** 43/43 strängar radgranskade, 9 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `simplemail/review-summary.md` och `simplemail/readback.json`.

- **PronounceIt:** 57/57 strängar radgranskade, 12 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `pronounceit/review-summary.md` och `pronounceit/readback.json`.

- **Ubuntu L10n:** 46/46 strängar radgranskade, 7 översättningar förbättrade. Granskningsflaggorna var redan satta och bekräftades på nytt. Se `ubuntu-l10n/review-summary.md` och `ubuntu-l10n/readback.json`.

- **elementary L10n:** 44/44 strängar radgranskade, 4 översättningar förbättrade. Granskningsflaggorna var redan satta och bekräftades på nytt. Se `elementary-l10n/review-summary.md` och `elementary-l10n/readback.json`.

- **GNOME L10n:** 54/54 strängar radgranskade, 15 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `gnome-l10n/review-summary.md` och `gnome-l10n/readback.json`.

- **L10n Glossary:** 62/62 strängar radgranskade, 4 översättningar förbättrade. Granskningsflaggorna var redan satta och bekräftades på nytt. Se `l10n-glossary/review-summary.md` och `l10n-glossary/readback.json`.

- **TM Manager:** 62/62 strängar radgranskade, 5 översättningar förbättrade. Granskningsflaggorna var redan satta och bekräftades på nytt. Se `tm-manager/review-summary.md` och `tm-manager/readback.json`.

- **Cert Watch:** 69/69 strängar radgranskade, 20 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `cert-watch/review-summary.md` och `cert-watch/readback.json`.

- **Desktop Editor:** 68/68 strängar radgranskade, 13 översättningar förbättrade. Exakt API-avläsning bekräftad för samtliga. Granskningsflaggorna var redan satta och bekräftades på nytt. Se `desktop-editor/review-summary.md` och `desktop-editor/readback.json`.

- **HA L10n:** 87/87 strängar radgranskade, 27 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `ha-l10n/review-summary.md` och `ha-l10n/readback.json`.

- **TTS Tester:** 77/77 strängar radgranskade, 26 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `tts-tester/review-summary.md` och `tts-tester/readback.json`.

- **ScummVM GTK:** 94/94 strängar radgranskade, 25 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `scummvm-gtk/review-summary.md` och `scummvm-gtk/readback.json`.

- **System Information:** 98/98 strängar radgranskade, 26 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `sysinfo-gtk/review-summary.md` och `sysinfo-gtk/readback.json`.

- **RPM Policy Checker:** 106/106 strängar radgranskade, 36 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `rpm-policy-checker/review-summary.md` och `rpm-policy-checker/readback.json`.

- **StoryMaker:** 107/107 strängar radgranskade, 26 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `story-maker/review-summary.md` och `story-maker/readback.json`.

- **OBD2 Viewer:** 112/112 strängar radgranskade, 51 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `obd2-viewer/review-summary.md` och `obd2-viewer/readback.json`.

- **svlang:** 121/121 strängar radgranskade i två resurser, 20 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `svlang/review-summary.md` och `svlang/readback.json`.

- **Debconf Translation Manager:** 142/142 strängar radgranskade i två resurser, 37 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `debconf-translator/review-summary.md` och `debconf-translator/readback.json`.

- **l10n-conv:** 158/158 strängar radgranskade i två resurser, 28 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `l10n-conv/review-summary.md` och `l10n-conv/readback.json`.

- **Folio:** 159/159 strängar radgranskade, 40 översättningar förbättrade. Exakt API-avläsning och samtliga granskningsflaggor bekräftade. Se `folio/review-summary.md` och `folio/readback.json`.
- **po-translate-ai:** 159/159 rader radgranskade, 12 översättningar förbättrade. API-värden och granskningsflaggor bekräftades. Se `po-translate-ai/review-summary.md`.


## Deepin Cloud Print – arkiverat projekt

- Alla 47 rader är kompletterade lokalt; Transifex API har `archived=true` och saknar därför ändringarna. Se `deepin-cloud-print/review-summary.md`.


## Deepin Graphics Driver Manager – arkiverat projekt

- Alla 54 strängar har fått svensk text lokalt. 43 tidigare förslag återanvändes och språkgranskades; ytterligare 11 rader täcktes. Transifex API visar `archived=true`; ändringarna är inte publicerade. Se `deepin-graphics-driver-manager/review-summary.md`.


## Avstämning av tidigare granskade projekt

Se `prior-receipt-reconciliation.md` och `prior-receipt-reconciliation.json`. Där finns radvisa live-avläsningar, beslut och granskningsflaggor för 3 470 tidigare granskade rader. 22 måltexter uppdaterades; 17 avvikande måltexter granskades och behölls. Flaggning nekades av Transifex för rader utan granskarbehörighet.

## LMMS – fortsatt radgranskning

- LMMS huvudresurs, rader 411–460: 50 rader radgranskade, 36 översättningstexter förbättrade inklusive upprepade kontexter. Alla 36 uppladdade och verifierade genom API-återläsning. Transifex nekade granskningsflaggan med HTTP 403. Underlag, full resurskopia och verktygsrapporter finns i `lmms/`.

## LMMS – radgranskning 461–510

- Granskade 50 rader mot källkod och rättade 11 strängar samt en upprepad kontext. Alla 12 uppdateringar uppladdades och återlästes exakt från Transifex. Kvalitetskontroller: inga fel eller varningar i l10n-lint; fullständigt underlag finns i `lmms/`.

## LMMS – radgranskning 511–560

- Granskade 50 rader mot källkoden och rättade 10 strängar samt fem upprepade kontexter. Alla 15 uppladdningar bekräftades via full API-återläsning. Kvalitetskontrollerna gav inga fel eller varningar i l10n-lint. Fullständigt underlag finns i `lmms/`.
