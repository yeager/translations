from pathlib import Path
import polib,json
r=Path(__file__).parent
base=r.parent/'fdroid-website-context-followup-20261231/website-pages.sv.po'
p=polib.pofile(str(base))
fix={
'Setup and maintenance of F-Droid repositories':'Skapa och underhålla F-Droid-förråd',
'There are four main git repositories hosted at GitLab:':'De fyra viktigaste Git-förråden finns på GitLab.',
'Our code is hosted on GitLab. Main projects include:':'Vår kod finns på GitLab. Bland de viktigaste projekten finns:',
'Paying for server resources':'Kostnader för serverresurser',
'Paying for merchandise (stickers)':'Kostnader för profilprodukter (klistermärken)',
'Received donations are an integral part of F-Droid as they support in:':'Donationerna är en viktig del av F-Droid och bidrar till att finansiera följande:',
'F-Droid Backer ($5/month)':'F-Droid-bidragsgivare (5 USD/månad)',
'F-Droid Supporter ($12/year)':'F-Droid-stödjare (12 USD/år)',
'Travel sponsorship for core contributors to organize, attend and host sessions at conferences, helping create an even bigger impact.':'Resestöd för de främsta bidragsgivarna så att de kan ordna, delta i och hålla pass på konferenser och därigenom öka projektets genomslag.',
'[Verifying downloaded F-Droid.apk](Verifying_Downloaded_APK) Verifying downloaded F-Droid.apk.':'[Verifiera den hämtade F-Droid.apk](Verifying_Downloaded_APK) Så verifierar du den hämtade filen.',
'F-Droid has a rich dataset of build logs, app metadata, and APK details. Discover and share our impact in numbers by:':'F-Droid har ett stort dataunderlag med byggloggar, appmetadata och APK-uppgifter. Utforska och visa vårt genomslag i siffror genom att:',
}
rows=[];seen=set()
for e in p:
 if e.msgid in fix:
  seen.add(e.msgid)
  assert not e.fuzzy
  if e.msgstr==fix[e.msgid]:continue
  rows.append({'source':e.msgid,'before':e.msgstr,'after':fix[e.msgid]});e.msgstr=fix[e.msgid]
assert seen==set(fix)
p.save(str(r/'website-pages.sv.po'))
(r/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(x['after'] for x in rows)+'\n')
q=polib.POFile();q.metadata=p.metadata
for x in rows:q.append(polib.POEntry(msgid=x['source'],msgstr=x['after']))
q.save(str(r/'catalog.po'))
