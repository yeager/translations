---
layout: page
title: 'Publicera webbplatsen'
---

F-Droids webbplats byggs med [Jekyll](https://jekyllrb.com/) och
[gitlab-ci](https://about.gitlab.com/features/gitlab-ci-cd/). Hela
webbplatsen använder nu ett vanligt Git-arbetsflöde med
[”fork”](https://docs.gitlab.com/ce/workflow/forking_workflow.html), som
stöds väl av GitLab och är välkänt från tjänster som GitHub. Alla sidor och
all information om appar och paket som distribueras av _f-droid.org_
genereras med vårt insticksprogram
[jekyll-fdroid](https://gitlab.com/fdroid/jekyll-fdroid), som hämtar
innehållet från [indexfilen för
_f-droid.org_](https://f-droid.org/repo/index-v1.jar).


### Testmiljö på utvecklingsforkar

Alla utvecklingsforkar av
[fdroid-website](https://gitlab.com/fdroid/fdroid-website) får automatiskt
en testserver som konfigureras och underhålls av _gitlab-ci_. Innehållet i
forkens _master_-gren publiceras automatiskt på [GitLab
Pages](https://pages.gitlab.io/). Till exempel finns _nicoalt_:s Git-fork på
<https://gitlab.com/nicoalt/fdroid-website>, och dess _master_-gren
publiceras automatiskt på <https://nicoalt.gitlab.io/fdroid-website>.


### Testmiljö för den officiella webbplatsen

Precis som för forkar publiceras _master_-grenen i webbplatsens huvudsakliga
Git-förråd, <https://gitlab.com/fdroid/fdroid-website>, automatiskt på
<https://fdroid.gitlab.io/fdroid-website>. Där kan du granska webbplatsens
aktuella tillstånd innan en utgåva taggas.


### Publicera på https://f-droid.org

När en uppdatering av webbplatsen har testats och är klar skapar en
utgåveansvarig en PGP-signerad versionstagg i det huvudsakliga
Git-förrådet. Publiceringsservern bevakar förrådet efter nya taggar. När den
ser en ny tagg kontrollerar den först taggens PGP-signatur med en manuellt
konfigurerad GnuPG-nyckelring som bara innehåller de publika nycklar som får
tagga webbplatsens utgåvor.

När Git-taggen har verifierats körs målet `f-droid.org` i
[.gitlab-ci.yml](https://gitlab.com/fdroid/fdroid-website/blob/master/.gitlab-ci.yml)
för att generera webbplatsens filer. Filerna kopieras sedan till rätt plats
på servrarna för _f-droid.org_.

Publiceringstaggarna använder ett namnschema för ”semantisk
versionshantering”:

* _\<major>.\<minor>_
* _\<minor>_ ökas vid varje publicering
* _\<major>_ ökas bara vid större ändringar
