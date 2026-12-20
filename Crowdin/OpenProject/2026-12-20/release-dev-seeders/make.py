import json,yaml
from pathlib import Path
D=Path(__file__).parent
src={str(x['id']):x for x in json.loads((D/'source-rows.json').read_text())}
tr=dict(zip(map(str,range(1544529,1544538,2)),['Webbplats','Marknadsföring','Talare','Säkerhet','UX']))
tr.update(dict(zip(map(str,range(1546293,1546314,2)),['Strukturera','Korrekturläs','Skriv om','Vänlig','Professionell','Kortfattad','Sammanfatta','Huvudpunkter','Lista','Tabell','Föreslå ämne'])))
tr['1585081']="""Vad roligt att du är med! Vi föreslår några saker du kan prova för att komma igång med OpenProject.

Upptäck de viktigaste funktionerna med vår [guidad rundtur]({{opSetting:base_url}}/projects/##project.identifier:demo_project/work_packages/?start_onboarding_tour=true).

_Välj bland följande steg:_

1. *Bjud in nya medlemmar till projektet*: &rightarrow; Gå till [Medlemmar]({{opSetting:base_url}}/projects/##project.identifier:demo_project/members) i projektmenyn.
2. *Visa arbetet i projektet*: &rightarrow; Gå till [Arbetspaket]({{opSetting:base_url}}/projects/##project.identifier:demo_project/work_packages) i projektmenyn.
3. *Skapa ett nytt arbetspaket*: &rightarrow; Gå till [Arbetspaket &rightarrow; Skapa]({{opSetting:base_url}}/projects/##project.identifier:demo_project/work_packages/new).
4. *Skapa och uppdatera en projektplan*: &rightarrow; Gå till [Projektplan]({{opSetting:base_url}}/projects/##project.identifier:demo_project/work_packages?query_id=##query.id:demo_project__query__project_plan) i projektmenyn.
5. *Aktivera fler moduler*: &rightarrow; Gå till [Projektinställningar &rightarrow; Moduler]({{opSetting:base_url}}/projects/##project.identifier:demo_project/settings/modules).
6. *Slutför dina uppgifter i projektet*: &rightarrow; Gå till [Arbetspaket &rightarrow; Uppgifter]({{opSetting:base_url}}/projects/##project.identifier:demo_project/work_packages/details/##wp.id:set_date_and_location_of_conference/overview?query_id=##query.id:demo_project__query__tasks).

Här hittar du våra [användarhandböcker](https://www.openproject.org/docs/user-guide/).
Hör gärna av dig om du har frågor eller behöver hjälp. Kontakta oss på [support[at]openproject.com](mailto:support@openproject.com)."""
tr['1585083']="""### Version 1.0

_Dokumentera vad den här versionen innehåller._

* Arbetspaketen i den här versionen är de som har målversion 1.0.
* Utgivningsdatumet är datumet för milstolpen *Release v1.0*.
* Öppna [Färdplan]({{opSetting:base_url}}/projects/##project.identifier:scrum_project/roadmap) för att följa alla versioners utveckling.
* Öppna [Projektinställningar &rightarrow; Versioner]({{opSetting:base_url}}/projects/##project.identifier:scrum_project/settings/versions) för att länka en annan wikisida till en version."""
tr['1585085']="""Vad roligt att du är med! Vi föreslår några saker du kan prova för att komma igång med OpenProject.

_Välj bland följande steg:_

1. *Bjud in nya medlemmar till projektet*: &rightarrow; Gå till [Medlemmar]({{opSetting:base_url}}/projects/##project.identifier:scrum_project/members) i projektmenyn.
2. *Visa produktbackloggen och sprintbackloggarna*: &rightarrow; Gå till [Backloggar]({{opSetting:base_url}}/projects/##project.identifier:scrum_project/backlogs) i projektmenyn.
3. *Skapa en sprint*: &rightarrow; Gå till [Backloggar]({{opSetting:base_url}}/projects/##project.identifier:scrum_project/backlogs) och klicka på ”+ Sprint” för att skapa en ny sprint. Flytta arbetspaket från backloggen till sprinten för att planera arbetet. Klicka på ”Starta sprint” när du är klar.
4. *Visa sprintens tavla*: &rightarrow; Gå till [Tavlor]({{opSetting:base_url}}/projects/##project.identifier:scrum_project/backlogs) &rightarrow; Öppna sprintens tavla genom att klicka på sprintens namn.
5. *Skapa ett nytt arbetspaket*: &rightarrow; Gå till [Arbetspaket &rightarrow; Skapa]({{opSetting:base_url}}/projects/##project.identifier:scrum_project/work_packages/new).
6. *Skapa och uppdatera en projektplan*: &rightarrow; Gå till [Projektplan](##query:scrum_project__query__project_plan) i projektmenyn.
7. *Aktivera fler moduler*: &rightarrow; Gå till [Projektinställningar &rightarrow; Moduler]({{opSetting:base_url}}/projects/##project.identifier:scrum_project/settings/modules).


Här hittar du våra [användarhandböcker](https://www.openproject.org/docs/user-guide/).
Hör gärna av dig om du har frågor eller behöver hjälp. Kontakta oss på [support[at]openproject.com](mailto:support@openproject.com)."""
tr['1585087']="""### Sprintplaneringsmöte

_Dokumentera ämnena för sprintplaneringsmötet._

* Tidsram 8 h
* Indata: Produktbacklogg
* Utdata: Sprintbacklogg

* Delas upp i två ytterligare tidsramar på 4 h:
    * Produktägaren presenterar [produktbackloggen]({{opSetting:base_url}}/projects/##project.identifier:scrum_project/backlogs) och prioriteringarna för teamet samt förklarar sprintmålet, som teamet måste ställa sig bakom. Tillsammans prioriterar de de ämnen i produktbackloggen som teamet ska arbeta med under nästa sprint. Teamet förbinder sig att leverera det som diskuterats.
    * Teamet detaljplanerar självständigt (utan produktägaren) och delar upp de diskuterade kraven i uppgifter för att sammanställa en [sprintbacklogg]({{opSetting:base_url}}/projects/##project.identifier:scrum_project/backlogs).


### Dagligt scrummöte

_Dokumentera ämnena för det dagliga scrummötet._

* Kort dagligt statusmöte för teamet.
* Tidsram högst 15 min.
* Ståmöte där följande ämnen från uppgiftstavlan diskuteras.
    * Vad planerar jag att göra före nästa dagliga scrummöte?
    * Vad har hindrat mitt arbete?
* Scrumledaren leder mötet och antecknar hinder för sprinten.
* Produktägaren kan delta för att hålla sig informerad.

### Sprintgranskning

_Dokumentera ämnena för sprintgranskningen._

* Tidsram 4 h
* Högst en timmes förberedelse per person.
* Teamet visar produktägaren och andra intresserade vad som har uppnåtts under sprinten.
* Viktigt: inga attrapper eller PowerPoint-presentationer! Visa endast färdig produktfunktionalitet (inkrement).
* Synpunkter från produktägaren, intressenter och andra är välkomna och tas med i det fortsatta arbetet.
* Utifrån den visade funktionaliteten beslutar produktägaren om inkrementet ska tas i drift eller vidareutvecklas. Det ger möjlighet till tidig avkastning på investeringen.

### Sprintretrospektiv

_Dokumentera ämnena för sprintretrospektivet._

* Tidsram 3 h
* Hålls efter sprintgranskningen och leds av scrumledaren.
* Teamet diskuterar sprinten, vad som gick bra och vad som behöver förbättras för att bli mer produktivt eller ha ännu roligare."""
assert len(tr)==20
(D/'translations.json').write_text(json.dumps(tr,ensure_ascii=False,indent=2)+'\n')
# Reconstruct the source tree from the API when the generated seed file is absent upstream.
root={}
for s in src.values():
 parts=s['context'].split('\n')[0].replace('root -> ','').split(' -> ');node=root
 for k in parts[:-1]:node=node.setdefault(k,{})
 node[parts[-1]]=s['text']
(D/'source-dev.yml').write_text(yaml.safe_dump({'en':root},allow_unicode=True,sort_keys=False))
