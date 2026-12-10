import json,requests
from pathlib import Path
ROOT=Path(__file__).parent
p=Path.home()/'.config/l10n/transifex.env'
e={x.split('=',1)[0]:x.split('=',1)[1].strip().strip('"\'') for x in p.read_text().splitlines() if '=' in x and not x.startswith('#')}
H={'Authorization':'Bearer '+e['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
rows=json.loads((ROOT/'live.json').read_text())
M={
5:('Grader','User progression levels in the forum; “betyg” means grades/ratings and is wrong.'),
10:("Poängregler",'These rules govern points, not grading.'),
13:("<i class='icon icon-flag'></i> Anmälda rapporter",'Flagged reports in the moderation menu.'),
14:('CjForum: <small>Visa profil</small>','Preserved HTML wrapper and translated the UI action.'),
15:('CjForum: <Small>Lägg till grad</Small>','Preserved source HTML tag casing.'),
16:('CjForum: <small>Anmälda objekt</small>','Preserved HTML wrapper; flagged means reported.'),
18:('CjForum: E-postmallar','Project page title.'),
19:('CjForum: Redigera e-postmall','Project page title.'),
22:('Versionsinformation','Standard Swedish UI label.'),
24:('Topplista över användare','Dashboard heading for top users.'),
26:('Tidpunkt för senaste inlägg','Column displays last-post time.'),
27:('CjForum-kontrollpanel','Swedish compound and project name.'),
28:('Ämneshanterare: Ämnen','Manager page title.'),
29:('Aktivitetshanterare','Manager page title.'),
30:('Poänghanterare','Manager page title.'),
31:('Hantering av aktivitetstyper','Manager page title.'),
32:('Kategorihanteraren: Redigera en ämneskategori','Corrected source typo semantically.'),
33:('Gradhanterare: Grader','Ranks here are user progression levels.'),
34:('Hantering av poängregler','Manager page title.'),
36:('Skanningsregler','Natural Swedish technical term.'),
40:('Aktivitetstypens namn','Natural Swedish field label.'),
41:('Appnamn','Compact Swedish label.'),
44:('Trendande ämnen','Dashboard heading.'),
47:('Användarhanterare','Manager page title.'),
50:('Aktiverad','Correct Swedish status adjective.'),
54:('Grad','User progression level, not rank position.'),
63:('Utför gruppåtgärder för de valda användarna','Explains batch operation.'),
64:('Tilldela grupp','Button action.'),
65:('Aktiverad','Status label.'),
66:('Blockera den här användaren','Natural Swedish instruction.'),
67:('Du kan inte blockera dig själv.','Natural Swedish error message.'),
68:('Flera grupper','Natural Swedish label.'),
69:('Kräv lösenordsåterställning','UI setting label.'),
70:('Ingen åtgärd','UI option label.'),
71:('Avblockera','Natural Swedish action.'),
72:('Ny inställning för åtgärden <strong>ta bort</strong> för det här ämnet samt den beräknade inställningen utifrån behörigheterna för den överordnade kategorin och användargruppen.','Permission description; preserved strong markup.'),
73:('Ny inställning för åtgärden <strong>redigera</strong> för det här ämnet samt den beräknade inställningen utifrån behörigheterna för den överordnade kategorin och användargruppen.','Permission description; preserved strong markup.'),
74:('Ny inställning för åtgärden <strong>ändra status</strong> för det här ämnet samt den beräknade inställningen utifrån behörigheterna för den överordnade kategorin och användargruppen.','Edit-state permission; preserved strong markup.'),
75:('Ny inställning för åtgärden <strong>ta bort</strong> för den här graden samt den beräknade inställningen utifrån gruppens behörigheter.','Rank permission; preserved strong markup.'),
76:('Ny inställning för åtgärden <strong>redigera</strong> för den här graden samt den beräknade inställningen utifrån gruppens behörigheter.','Rank permission; preserved strong markup.'),
77:('Ny inställning för åtgärden <strong>ändra status</strong> för den här graden samt den beräknade inställningen utifrån gruppens behörigheter.','Edit-state permission; preserved strong markup.'),
79:('Ämnesinformation','Natural Swedish heading.'),
82:('Välj kategori för flytt eller kopiering','Natural Swedish instruction.'),
83:('Om du väljer att kopiera ett ämne tillämpas alla andra valda åtgärder på kopian. Annars tillämpas åtgärderna på det valda ämnet.','Preserved meaning and distinguished copy from selected source.'),
84:('Välj eller ändra ämne','Natural Swedish action.'),
85:('Välj/ändra','Compact button label.'),
86:('Välj en överordnad kategori','Natural Swedish label.'),
87:('De här inställningarna gäller ämneslayouter, om de inte ändras för ett enskilt menyalternativ.','Configuration description.'),
88:('De här inställningarna gäller blogg- och utvalda layouter, om de inte ändras för ett enskilt menyalternativ.','Configuration description.'),
89:('Blogg- och utvalda layouter','Configuration label.'),
90:('De här inställningarna gäller alternativen för ämneskategorier, om de inte ändras i inställningarna för en enskild kategori eller ett menyalternativ.','Configuration description.'),
91:('De här inställningarna gäller alternativen för ämneskategorier, om de inte ändras i inställningarna för en enskild kategori eller ett menyalternativ.','Configuration description.'),
92:('De här alternativen styr layouten på sidan där ämnen redigeras.','Configuration description.'),
93:('De här inställningarna styr hur ämneskomponenten integreras med andra tillägg.','Configuration description.'),
94:('De här inställningarna gäller listlayouter, om de inte ändras för ett enskilt menyalternativ eller en kategori.','Configuration description.'),
95:('De här inställningarna gäller användarprofilsidorna.','Configuration description.'),
96:('Flödesbegränsning','Forum anti-flood control; clearer Swedish than “Flood-kontroll”.'),
97:('Inställningarna nedan gäller flödesbegränsningen för ämnen och svar.','Configuration description.'),
98:('Aktivitet','Configuration label.'),
99:('De här inställningarna gäller aktivitetssidan.','Configuration description.'),
100:('Svara på ämnen','Permission label.'),
101:('Om detta är aktiverat kan användare i den här gruppen svara på ämnen.','Permission description.'),
102:('Visa svar','Permission label.'),
103:('Om detta är aktiverat kan användare i den här gruppen visa svar.','Permission description.'),
104:('Moderera ämnen','Permission label.'),
105:('Om detta är aktiverat måste ämnen som användare i den här gruppen publicerar godkännas manuellt av en administratör eller en användare med behörighet att ändra status.','Permission description.'),
106:('Moderera svar','Permission label.'),
107:('Om detta är aktiverat måste svar som användare i den här gruppen publicerar godkännas manuellt av en administratör eller en användare med behörighet att ändra status.','Permission description.'),
108:('Betygsätt (gilla/ogilla)','Permission label.'),
109:('Ändra status för egna inlägg','Permission label.'),
110:('Om detta är aktiverat kan användare publicera och avpublicera sina egna ämnen och svar.','Permission description.'),
111:('Om detta är aktiverat kan användare gilla och ogilla ämnen och svar.','Permission description.'),
112:('Visa','Permission action; current “Vy” is a noun and incorrect in this label.'),
113:('Om detta är aktiverat kan användare i den här gruppen visa innehåll.','Permission description.'),
114:('Ladda ned bilagor','Permission label.'),
115:('Om detta är aktiverat kan användare i den här gruppen ladda ned bilagor.','Permission description.'),
117:('Om detta är aktiverat kan användare ta bort sina egna ämnen och svar.','Permission description.'),
118:('Personliga meddelanden','Permission label for private messaging.'),
119:('Om detta är tillåtet kan användare i den här gruppen använda funktionen för personliga meddelanden.','Permission description.'),
121:('Tillåter användare att bifoga filer till ämnen och svar.','Permission description.'),
122:('Visa profil','Permission label.'),
123:('Tillåter användare i den här gruppen att visa andra användares profiler.','Permission description.'),
124:('Inställningar för ämneshanteraren','Configuration section title.'),
125:('Standardkategori','Field label.'),
126:('Om du väljer Ja kan du bara skapa ämnen i kategorin som valts nedan.','Configuration description.'),
127:('Lista eller blogg: När du har valt visningsläge<br />ska du ange alternativen för den önskade layouten.','Preserved HTML line break.'),
128:('Välj om ämnen ska visas i en lista eller i bloggformat när du öppnar en kategori.','Configuration description.'),
129:('List- eller blogglayout','Configuration label.'),
}
changes=[]
for i,(target,reason) in M.items():
 r=rows[i];old=(r.get('translation') or {}).get('other')
 if old==target:continue
 changes.append({'index':i,'id':r['id'],'key':r['key'],'source':r['source'].get('other',''),'before':old,'after':target,'reason':reason})
receipts=[]
for c in changes:
 u='https://rest.api.transifex.com/resource_translations/'+c['id']
 body={'data':{'id':c['id'],'type':'resource_translations','attributes':{'strings':{'other':c['after']}}}}
 q=requests.patch(u,headers=H,json=body,timeout=60)
 if not q.ok:raise RuntimeError(f"PATCH failed at {c['index']}: {q.status_code} {q.text[:300]}")
 g=requests.get(u,headers=H,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=(a.get('strings') or {}).get('other')
 assert got==c['after'],(c['index'],got,c['after'])
 receipts.append({**c,'readback':got,'reviewed':a.get('reviewed')})
(ROOT/'batch-001-readback.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
print('changed',len(receipts),'readback verified',len(receipts))
