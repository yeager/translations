import json
from pathlib import Path
D=Path(__file__).parent;p=D/'review-proposal.json';rows=json.load(open(p))
changes={41:'”Det är ingenting att dö. Det fruktansvärda är att inte leva.” {NEWLINE} – Victor Hugo, Les Misérables{NEWLINE} {NEWLINE} När hjältar dör lever deras gärningar vidare. XCOM-soldaternas bedrifter glöms inte när de stupar i ärorik strid. {NEWLINE} {NEWLINE} Orden tilldelas den soldat som har högst poäng bland de stupade. Utmärkelsen ges till nya soldater bland de stupade eftersom de hade högst poäng vid dödstillfället. Flera soldater kan få denna postuma hedersbetygelse.',124:'Ges till en soldat som har räddat en kamrat från dödens rand.',144:'Athenas utmärkelse',125:'”Nej, du kommer inte att dö när jag vakar”, sade Doc. Strax innan helikoptern kom stannade hjärtat. Doc återupplivade honom genom bröstkompressioner och mun mot mun-metoden. Till slut kom helikoptern och vi bar in honom.” {NEWLINE} – Stephen Paul Campos {NEWLINE} {NEWLINE} När en soldat ligger medvetslös och blöder på slagfältet är den här soldaten en ängel som vet hur man får hen tillbaka. {NEWLINE} {NEWLINE} Utmärkelsen delas ut varje gång en skadad återupplivas, högst tre gånger.'}
arr=[]
for i,v in changes.items():
 old=rows[i]['target']['other']
 if old!=v:arr.append({'string_id':rows[i]['string_id'],'translation_id':rows[i]['translation_id'],'key':rows[i]['key'],'old_target':old,'new_target':v});rows[i]['target']={'other':v}
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'terminology-followups.json').write_text(json.dumps(arr,ensure_ascii=False,indent=2)+'\n');print('changes',len(arr))
