from pathlib import Path
import yaml
p=(Path(__file__).resolve().parents[1]/'proposed/config/locales/wrapped.sv.yml')
d=yaml.safe_load(p.read_text())
fix={
'scenes.distance.title':'Rest sträcka','scenes.countries.new.other':'%{count} nya i år','scenes.busiest_month.title':'Mest aktiva månaden','scenes.transport.title':'Så reste du','scenes.year_over_year.detail':'Länder %{countries} · Städer %{cities}','scenes.summary.title':'Ditt år i korthet','scenes.summary.cities.other':'%{count} städer',
'card.eyebrow':'Mitt reseår %{year}','show.title':'Ditt reseår %{year}','show.back':'Tillbaka till årssammanfattningen','show.previous':'Föregående','show.share':'Dela','show.download':'Ladda ned','show.hidden_from_public':'Dolt på ditt offentliga kort. Aktivera det nedan för att dela det.',
'show.not_enough_data':'Det finns ännu inte tillräckligt med data för en årssammanfattning. När dina positioner har kopplats till länder visas ditt år här.',
'panel.title':'Dela ditt reseår','panel.enabled':'Offentlig länk','panel.active_digest':'Din årssammanfattning har en offentlig länk. Ändringar här visas för alla med länken.',
'panel.unconfirmed':'Det gick inte att bekräfta ändringen. Länken kan fortfarande vara offentlig. Ladda om för att kontrollera delningsinställningarna.',
'panel.reload':'Ladda om','panel.enabled_hint':'När du aktiverar detta skapas en offentlig länk till din årssammanfattning. Alla med länken kan se den tills du återkallar den.',
'panel.passport_heading':'Endast offentligt resepass','panel.visibility.map':'Karta över besökta länder','panel.visibility.transport':'Så reste du','panel.visibility.time_by_country':'Tid per land (kräver kartan)','panel.visibility.achievements':'Prestationer som låsts upp i år','panel.never_shared':'Positioner och spår delas aldrig.',
'digests.open_wrapped':'Ditt reseår','digests.refresh':'Uppdatera','public.description':'Ett reseår i överblick, skapat med Dawarich.',
'public.cta_heading':'Skapa din egen årssammanfattning','nudge.reminder':'Årlig påminnelse om reseåret',
'nudge.subject':'Dawarich · Ditt resepass för %{year} är klart','nudge.title':'Ditt resepass för %{year} är klart','nudge.content':'Ta en titt på ditt reseår.','nudge.cta':'Öppna mitt resepass','nudge.alt':'Ditt resepass för %{year}','nudge.footer':'Du får detta eftersom årliga sammanfattningar via e-post är aktiverade.',
'email.title':'Ditt reseår %{year} i detalj','email.intro':'Ditt reseår med alla detaljer. Det här e-postmeddelandet är privat och visar därför även stadsnamn och tiden du tillbringade på varje plats.',
'email.first_time.heading':'Första besöken','email.time.countries':'Mest tid, per land','email.time.cities':'Mest tid, per stad','email.transport.heading':'Så reste du','email.all_time.heading':'Totalt genom tiderna',
'email.share.body':'Vill du dela ditt år? Öppna årssammanfattningen och välj vad som ska visas offentligt.','email.share.cta':'Dela mitt reseår',
'email.upsell.title':'Se hela din historik utöver 12 månader','email.upsell.body':'Din plan omfattar de senaste 12 månaderna av din historik. Med fullständig historik kan du se tillbaka på alla år du har registrerat.','email.upsell.cta':'Visa planer',
'passport.achievements':'Prestationer','passport.collection':'Samling','passport.earned':'Upplåst %{year}','passport.cover_title':'Resepass','passport.open':'Öppna resepass','passport.fields.year':'År','passport.fields.new_countries':'Första besöken','passport.visas':'Besök','passport.first_entry':'Första besöket','passport.days.other':'%{count} dagar','passport.by_month':'Per månad','passport.transport':'Färdsätt','passport.issued':'Utfärdat av Dawarich utifrån en platshistorik som ägaren sparar.','passport.page':'Sida %{number}'
}
for k,v in fix.items():
 cur=d['sv']['wrapped']
 for x in k.split('.')[:-1]: cur=cur[x]
 cur[k.split('.')[-1]]=v
p.write_text(yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=100))
print('corrected',len(fix))
