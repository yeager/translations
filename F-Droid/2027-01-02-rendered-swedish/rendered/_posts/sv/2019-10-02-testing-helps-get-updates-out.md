---
author: eighthave
layout: post
title: 'Testning hjälper oss att få ut uppdateringar'
---

Efter några månaders uppehåll körs vår testmiljö för den kompletta
byggservern igen, tack vare teamet bakom [Reproducible
Builds](https://reproducible-builds.org/) som står för
infrastrukturen. Dessa jobb för kontinuerlig integration (CI) skapar en
[komplett
byggserver](https://jenkins.debian.net/job/reproducible_setup_fdroid_build_environment/)
från grunden en gång i veckan utifrån aktuell källkod (till exempel
_master_). Den här serverinstansen används sedan för att [bygga alla
appar](https://jenkins.debian.net/job/reproducible_fdroid_build_apps/) som
ännu inte har byggts på den här maskinen. När vi fick igång CI-jobben igen
upptäckte vi ett [viktigt
problem](https://jenkins.debian.net/job/reproducible_fdroid_test/259/console)
som hade hindrat publicering av uppdateringar i över en vecka.

Vi får ofta frågor om hur man kan bidra till F-Droid. Ett mindre synligt men
ändå viktigt sätt att bidra är att övervaka dessa CI-jobb och sedan felsöka
orsaken till eventuella problem. Alla dessa servermiljöer är automatiserade
och all programvara som driver f-droid.org är fri programvara.

Vem som helst kan följa CI-testerna. De officiella testerna för bygg- och
publiceringsprocessen listas i [fdroidserver-projektets
README](https://gitlab.com/fdroid/fdroidserver/#readme). Vi välkomnar sedan
sammanslagningsförfrågningar för att [åtgärda
problemet](https://gitlab.com/fdroid/fdroidserver/merge_requests/679),
ärenden för att rapportera och följa problemet eller rentav en diskussion om
det i vårt chattrum.
