---
author: eighthave
layout: post
title: 'Köra emulatortester i GitLab CI'
---

GitLab CI (kontinuerlig integration) har blivit en viktig del av F-Droids
gemenskapsprocesser. Det är fri programvara, bygger på öppna standarder och
fungerar bra. Det sista som saknas i vårt ekosystem för testning är ett
tillförlitligt sätt att köra tester i riktiga Android-emulatorer. Tack vare
påtryckningar från flera personer testar Google nu faktiskt att köra
[Android-emulatorerna i
Docker](https://github.com/google/android-emulator-container-scripts). Och
de senaste versionerna av SDK-paketet _emulator_ fungerar faktiskt utan att
[krascha
omedelbart](https://github.com/google/android-emulator-container-scripts/issues/21)!
Det här är de mest lovande nyheterna på länge om att använda fria emulatorer
för Android-testning. Det går dock inte helt smidigt ännu, och för att få
emulatorerna att köra i GitLab CI krävs fortfarande en del trixande. Våra
krav är:

* Fungerar på de delade standardkörarna på gitlab.com.
* Fungerar utan KVM eller extra privilegier.
* Använder KVM när det finns tillgängligt.

Det vi har nu ger oss grunden för vår vanliga CI-konfiguration för
[_fdroidclient_](https://gitlab.com/fdroid/ci-images-client). Tidigare var
vi begränsade till gamla _armeabi-v7a_-emulatorer, som körs nästan ofattbart
långsamt. Det var de enda systemavbildningarna för emulatorer som fungerade
i Docker utan KVM-stöd. Även med KVM-stöd verkar emulatorn vara ganska
instabil. Stabiliteten har förbättrats, men är fortfarande inte tillräcklig.

Det glädjande är att det nu är tillräckligt stabilt att köra emulatorn i
Docker för att utvecklare ska kunna bygga lösningar kring det, som att köra
emulatorer i [GitHub
Actions](https://github.com/marketplace/actions/android-emulator-runner/).
Så länge många använder Googles emulatorer bör Google fortsätta ta hand om
dem. F-Droids emulatorkonfiguration är fri programvara, med en
Debian-baserad avbildning på GNU/Linux-körmiljöer. Alla projekt som använder
GitLab CI kan använda konfigurationen för att köra emulatorer vid exempelvis
sammanslagningsförfrågningar.

Det är viktigt att använda systemavbildningarna `default` i stället för
`google_apis`. De innehåller inte binärfilerna för Google Play och Googles
appar, och Googles appar verkar göra uppstarten betydligt
långsammare. Dessutom verkar systemavbildningarna `android-22` till
`android-27` kräva mindre resurser än de nyare, så pass mycket att de nyare
sannolikt inte fungerar alls för vissa projekt.

[microG:s förråd med
systemavbildningar](https://github.com/microg/GmsCore/wiki/Development-Tools)
är också
[inkluderat](https://gitlab.com/fdroid/ci-images-client/-/commit/85ed9490) i
F-Droids konfiguration. Det finns för närvarande två avbildningar:

* `system-images;android-29;microg;x86_64`
* `system-images;android-23;microg;x86` – kräver emulator v28 eller äldre
  eftersom den saknar en ”ranchu”-kärna.

## Användning

[Konfigurationen för
_fdroidclient_](https://gitlab.com/fdroid/fdroidclient/-/blob/8c2fa955/.gitlab-ci.yml)
använder YAML-mallar för att göra det enkelt att välja specifika
emulatorkonfigurationer, närmare bestämt
[`test-template`](https://gitlab.com/fdroid/fdroidclient/-/blob/8c2fa955/.gitlab-ci.yml#L24),
[`connected-template`](https://gitlab.com/fdroid/fdroidclient/-/blob/8c2fa955/.gitlab-ci.yml#L80)
och
[`kvm-template`](https://gitlab.com/fdroid/fdroidclient/-/blob/8c2fa955/.gitlab-ci.yml#L109).

Vi använder microg-avbildningen i _fdroidclient_ så här:

```yaml
kvm 29 microg x86_64:
  <<: *kvm-template

no-accel 29 microg x86_64:
  <<: *test-template
  <<: *connected-template
```

* För att underlätta felsökning finns emulatorns startlogg för kärnan i
  projektets rotkatalog i _kernel.log_ och hela logcat-utdata i
  _logcat.txt_. De kan inkluderas i `artifacts:` för enkel åtkomst.
* För att köra jobben som använder KVM behöver du först en GitLab CI-körare
  med KVM-stöd som är märkt med `fdroid` och `kvm`. Sedan behöver du sätta
  variabeln `RUN_KVM_JOBS` till `true` i CI/CD-inställningarna.

För att föra utvecklingen av emulatortester i GitLab CI framåt finns en
wikisida med tips, knep, fallgropar och nya rön:

* <https://gitlab.com/fdroid/wiki/-/wikis/Running-emulators-in-GitLab-CI>
