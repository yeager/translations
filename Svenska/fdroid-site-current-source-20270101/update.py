import polib,json,copy
from pathlib import Path
p=Path(__file__).parent
old=polib.pofile(str(p.parent/'fdroid-website-readiness-20261231/website-docs.sv.po'))
pot=polib.pofile(str(p/'inclusion.pot'))
key=lambda e:(e.msgctxt,e.msgid,e.msgid_plural)
translations={
'Applications submitted to the repository must meet the following minimum quality standards:':'Appar som skickas in till förrådet måste uppfylla följande minimikrav på kvalitet:',
'Active maintenance:':'Aktivt underhåll: Appen måste underhållas aktivt när den inkluderas. Författaren förväntas åta sig att fortsätta underhålla den. Appar som har fasats ut, övergetts eller på annat sätt saknar underhåll får inte inkluderas.',
'Functionality:':'Funktionalitet: Appen måste fungera och tillhandahålla de funktioner och möjligheter som anges i beskrivningen.',
'Native integration:':'Inbyggd integration: Appar som främst omsluter eller bäddar in en webbplats måste erbjuda meningsfulla inbyggda funktioner eller förbättringar utöver att bara visa webbplatsen.',
'Practical usefulness:':'Praktisk nytta: Appen måste ha praktisk nytta för slutanvändarna. Demoprogram, konceptprojekt och appar utan ett meningsfullt syfte för slutanvändarna får inte inkluderas.',
'Unique value:':'Unikt värde: Appen måste erbjuda meningsfull funktionalitet, förbättringar eller andra fördelar. Appar som bara innebär mindre ändringar av varumärkesprofilen eller är kopior utan att tillföra något väsentligt jämfört med befintliga aktivt underhållna appar i förrådet är i regel inte godtagbara.',
'The application must have been actively developed':'Appen måste ha utvecklats aktivt och offentligt i minst sex månader innan en sammanslagningsbegäran skickas in. Kravet bidrar till att säkerställa att bidragen visar på varaktig utveckling och mognad, samtidigt som hänsyn tas till bidragsgivarnas begränsade tid och kapacitet. Begäranden som inte uppfyller kravet kommer i regel inte att behandlas, om inte något av följande undantag gäller:',
'Established user base:':'Etablerad användarbas: Appen har en dokumenterad aktiv användarbas, med belägg utöver enbart nedladdningsstatistik.',
'F-Droid contributor history:':'Tidigare bidrag till F-Droid: Författaren har en etablerad historik av att underhålla andra appar i F-Droid.',
'Event-specific applications:':'Evenemangsspecifika appar: Appen har utvecklats särskilt för ett visst evenemang.',
}
path='_docs/Inclusion_Policy.md'
current={key(e) for e in pot}
existing={key(e) for e in old}
removed=[];added=[]
for e in list(old):
 if any(o[0]==path for o in e.occurrences) and key(e) not in current:
  e.occurrences=[o for o in e.occurrences if o[0]!=path]
  if not e.occurrences:
   removed.append(e.msgid);old.remove(e)
for e in pot:
 if key(e) in existing:continue
 matches=[v for k,v in translations.items() if e.msgid.startswith(k)]
 assert len(matches)==1,e.msgid
 x=copy.deepcopy(e);x.msgstr=matches[0];x.flags=[f for f in x.flags if f!='fuzzy'];x.occurrences=[(path,'')]
 old.append(x);added.append({'source':x.msgid,'translation':x.msgstr})
assert len(added)==10
old.save(str(p/'website-docs.sv.po'))
(p/'changes.json').write_text(json.dumps({'added':added,'removed':removed},ensure_ascii=False,indent=2)+'\n')
(p/'changed.txt').write_text('\n'.join(x['translation'] for x in added)+'\n')
assert not old.untranslated_entries() and not old.fuzzy_entries()
print(len(old),'entries;',len(added),'added;',len(removed),'removed')
