---
layout: page
title: Verifieringsserver
---

Syftet med en [verifieringsserver](https://verification.f-droid.org) är att
automatiskt reproducera officiella utgåvor som publicerats av f-droid.org
eller någon annan server. Den kallas också en
[ombyggare](https://reproducible-builds.org/tools/#rebuilder-backends).
Processen säkerställer att allt i utgåvans APK-fil kommer från källkoden och
att inget har lagts till under bygget. Det är också användbart för att
kontrollera att byggprocessen inte inkluderar proprietära bibliotek.

Slutmålet är en enkel installation som vem som helst kan göra och som
kontinuerligt letar efter nypublicerade paket, bygger dem själv och
bekräftar att binärfilerna stämmer exakt överens. Många problem återstår att
lösa innan vi når dit, men grundidén har redan testats och fungerar. Se
kommandot `fdroid verify`.

Resultaten från flera verifieringsservrar skulle sedan kunna göras
tillgängliga för F-Droid-klienten. Tanken är att konfigurera klienten så att
den inte litar på en binärfil förrän flera verifieringsservrar är överens om
att den är korrekt.


## Verifiering med APK-signatur

Verifieringen [fungerar för
närvarande](https://gitlab.com/fdroid/buildbot/-/blob/988fc009/master/master.cfg#L155)
genom att bygga en ny osignerad APK-fil och sedan
[kopiera](https://gitlab.com/fdroid/fdroidserver/-/blob/2.4.0/fdroidserver/common.py#L3773)
signaturen från den befintliga APK-filen till den nya. Om signaturen kan
verifieras har APK-filen reproducerats och markeras som verifierad. Annars
skapas en [diffoscope](https://diffoscope.org)-logg som visar skillnaderna
mellan byggena. Verifieringsservern behöver bara kunna bygga, den behöver
inte kunna signera.


## Konfigurera en verifieringsserver

Verifieringsservern hanteras med en
[Ansible-körbok](https://gitlab.com/fdroid/fdroid-verification-server) som
installeras på en server med Debian stable och som är konfigurerad för att
köra containrar med Podman utan root. Det är den som driver
<https://verification.f-droid.org>, men lösningen är fortfarande ganska rå,
så räkna med en del justeringar. Vi välkomnar bidrag. Målet är att
konfigurationen ska bli tillräckligt generell för att underhållare av alla
F-Droid-kompatibla förråd ska kunna använda den för ombyggen.
