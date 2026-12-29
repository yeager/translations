from pathlib import Path
import csv,yaml
p=Path(__file__).resolve().parents[1]
fix={
'Cancel':'Avbryt','Distance':'Avstånd','Delete':'Radera','Points':'Punkter','Name':'Namn','Email':'E-post','Upgrade to Pro':'Uppgradera till Pro','Close':'Stäng','Are you sure?':'Är du säker?','Places':'Platser','%{count} day':'%{count} dag','%{count} days':'%{count} dagar','Total distance':'Totalt avstånd','Search':'Sök','Status':'Status','Family':'Familj','Edit':'Redigera','No data':'Inga data','Cities':'Städer','Settings':'Inställningar','Replay':'Spela upp igen','Tags':'Taggar','API key':'API-nyckel','close':'stäng','Actions':'Åtgärder','Best regards,':'Vänliga hälsningar,','Tracks':'Spår','Cycling':'Cykling','more':'mer','Share':'Dela','Countries visited':'Besökta länder','Settings updated':'Inställningarna har uppdaterats','Imports':'Importer','Hello':'Hej','Password':'Lösenord','Members':'Medlemmar','ago':'sedan','Active days':'Aktiva dagar','Monthly digest':'Månadssammanfattning','Timeline':'Tidslinje','Layers':'Lager','Photos':'Foton','Confirmed':'Bekräftad','Previous day':'Föregående dag','Next day':'Nästa dag','Magic phrase (optional)':'Hemlig fras (valfri)','Create share link':'Skapa delningslänk','Countries & Cities':'Länder och städer','%{count} first time':'%{count} första gången','Current password':'Nuvarande lösenord','Forgot your password?':'Glömt ditt lösenord?','Subscribe':'Prenumerera','Exports':'Exporter','Created':'Skapad','1 hour':'1 timme','6 hours':'6 timmar','24 hours':'24 timmar','Last 7 days':'Senaste 7 dagarna','Delete Family':'Radera familj','Invited':'Inbjuden','Expires':'Upphör att gälla','Location Request':'Platsförfrågan','Expired':'Utgången','Visits':'Besök','Created at':'Skapad','Back to imports':'Tillbaka till importer','Activity breakdown':'Aktivitetsfördelning','Driving':'Bilfärd','Walking':'Promenad','Stationary':'Stillastående','Running':'Löpning','More':'Mer','days':'dagar','Today':'I dag','Movement and wellness':'Rörelse och välbefinnande','Available on Pro':'Tillgängligt i Pro','Days traveling':'Resdagar','and':'och','Search places':'Sök platser','Welcome to Dawarich!':'Välkommen till Dawarich!','Heatmap':'Värmekarta','Fog of War':'Krigsdimma','Suggested':'Föreslagen','Create Visit':'Skapa besök','Create Place':'Skapa plats','Back':'Tillbaka','Map':'Karta','Merge':'Slå ihop','Unknown':'Okänd','Save':'Spara','Delete this visit? Your location points stay.':'Radera det här besöket? Dina positionspunkter finns kvar.','Coordinates':'Koordinater',
'Leave blank to share without a phrase, or use the auto-generated phrase.':'Lämna tomt för att dela utan en fras eller använd den automatiskt genererade frasen.',
}
with (p/'qa/main-draft-review.tsv').open() as h: rows=list(csv.DictReader(h,delimiter='\t'))
d=yaml.safe_load((p/'main-draft/sv.yml').read_text());count=0
for r in rows:
 if r['review']!='pending' or r['English'] not in fix:continue
 val=fix[r['English']];cur=d['sv']
 for k in r['key'].split('.')[:-1]:cur=cur[int(k)] if isinstance(cur,list) else cur[k]
 k=r['key'].split('.')[-1]
 if isinstance(cur,list):cur[int(k)]=val
 else:cur[k]=val
 r['Swedish draft']=val;r['origin']='Shared terminology correction';r['review']='term reviewed, context pending';count+=1
(p/'main-draft/sv.yml').write_text(yaml.safe_dump(d,allow_unicode=True,sort_keys=False,width=110))
with (p/'qa/main-draft-review.tsv').open('w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0].keys(),delimiter='\t');w.writeheader();w.writerows(rows)
print('term reviewed',count)
