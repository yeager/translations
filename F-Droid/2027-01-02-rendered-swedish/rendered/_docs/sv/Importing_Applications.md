---
layout: page
title: 'Importera appar'
---


För att komma igång med att inkludera en ny app kan du använda `fdroid
import` för att skapa ett nytt mallprojekt. Det finns två sätt att börja,
antingen med ett klonat Git-förråd:

```bash
git clone https://gitlab.com/fdroid/fdroidclient
cd fdroidclient
fdroid import
```

eller med en URL till en projektsida:

```bash
fdroid import --url=http://address.of.project
```

När du anger en URL med flaggan `--url=` använder `fdroid import` den för
att hämta information om projektet. Om skriptet hittar ett Git-förråd klonar
det också förrådet. URL:en måste peka på ett projekt i ett format som
skriptet förstår. För närvarande stöds följande alternativ:

1.  GitLab – `https://gitlab.com/<PROJECTNAME>/<REPONAME>`
3.  GitHub – `https://github.com/<USER>/<PROJECT>`
4.  Bitbucket – `https://bitbucket.org/<USER>/<PROJECT>/`
5.  NotABug – `https://notabug.org/<USER>/<PROJECT>`
6.  Git – `git://<REPO>` eller `https://<REPO>`

Beroende på projekttyp kan olika mycket information hämtas. En fristående
förråds-URL, som en med git://, är det minst lämpliga alternativet eftersom
du då måste ange mycket mer manuellt. Gradle-baserade byggen bör
identifieras automatiskt för alla typer, men länkar till ärendehanterare kan
inte anges för rena Git-projekt. Du kan också använda något av följande
argument för att fylla i dina metadata i förväg:

* `-u <URL>`, `--url=<URL>`: Projektets URL att importera från.
* `-s <DIR>`, `--subdir=<DIR>`: Sökväg till Android-projektets huvudkatalog
  om den inte ligger i roten.
* `-c <CATEGORIES>`, `--categories=<CATEGORIES>`: Kommaseparerad lista med
  kategorier.
* `-l <LICENSE>`, `--license=<LICENSE>`: Projektets övergripande licens.
* `--revision <REV>`: Anger en annan revision eller Git-gren för den första
  importen

Om importen lyckas skapas en metadatafil. Du behöver redigera den för att
kontrollera informationen och fylla i det som saknas.

Om det misslyckas får du veta varför. Om källkoden hann hämtas kan du
undersöka den i `tmp/importer`, där en fullständig utcheckning finns.

En vanlig orsak till att den första importen misslyckas är att
projektkatalogen ligger i en underkatalog i förrådet. Kör då importen igen
med alternativet `--subdir` för att ange var den finns. Skriptet försöker
inte avgöra det automatiskt eftersom det kan finnas flera alternativ.
