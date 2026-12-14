import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-webextension-live-joined.json'));prior=json.load(open('/home/yeager/Dokument/ChatGPT/l10n/translations-ha164/Transifex/2026-12-07/nextcloud-passman-connection-errors-review-receipt.json'));prior_ids={r['id'].rsplit(':l:sv',1)[0] for r in prior['rows']};rows=[r for r in live if r['source_id'] not in prior_ids][80:120]
fixes={
'Server URL':({'other':'Serveradress'},'”Serveradress” är idiomatisk svenska och samordnas med den etablerade termen i Android-appen.'),
'Select the vault that you want to keep in sync with the webbrowser.':({'other':'Välj det valv som du vill hålla synkroniserat med webbläsaren.'},'Rättar webbrowser till webbläsare och gör instruktionen direkt och naturlig.'),
'Warning! Your master password will be stored in plaintext.':({'other':'Varning! Huvudlösenordet kommer att sparas i klartext.'},'Bevarar den säkerhetsvarningens innebörd och lägger till källans avslutande punkt.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, utvecklarkommentar och webbläsartilläggets UI-kontext. Befintlig svenska är korrekt; terminologi och platshållare bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman WebExtension','resource':'passman-webextension','resource_id':'o:nextcloud:p:nextcloud:r:passman-webextension','review_date':'2026-12-14','batch_number':3,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-webextension-reviewed-batch-003-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
