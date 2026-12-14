import json,pathlib
p=pathlib.Path(__file__).parent;live=json.load(open(p/'passman-webextension-live-joined.json'));prior=json.load(open('/home/yeager/Dokument/ChatGPT/l10n/translations-ha164/Transifex/2026-12-07/nextcloud-passman-connection-errors-review-receipt.json'));prior_ids={r['id'].rsplit(':l:sv',1)[0] for r in prior['rows']};rows=[r for r in live if r['source_id'] not in prior_ids][160:200]
fixes={
'Passman extension is locked, unlock to use it':({'other':'Passman-tillägget är låst. Lås upp det för att använda det.'},'Anger tydligt att det är webbläsartillägget, inte Passman-kontot eller valvet, som är låst.'),
'Clear tab url filter':({'other':'Rensa URL-filtret för fliken'},'Tydliggör att filtret gäller fliken och följer svensk ordföljd.'),
'Nextcloud server setup':({'other':'Konfiguration av Nextcloud-servern'},'Bestämd form passar den namngivna Nextcloud-servern i inställningskortet.'),
'Setup your Nextcloud server and vault credentials':({'other':'Konfigurera Nextcloud-servern och valvets inloggningsuppgifter'},'Gör ägandeförhållandet tydligt och använder etablerad term för credentials.'),
'Setup page specific rules to customize the global extension behavior. This is currently build only for domains, not for specific paths. (may coming in future)':({'other':'Skapa sidspecifika regler som anpassar tilläggets globala beteende. Reglerna gäller för närvarande endast domäner, inte enskilda sökvägar. Stöd för sökvägar kan komma senare.'},'Bevarar även källans besked om att regler för enskilda sökvägar kan tillkomma i framtiden; rättar samtidigt källans grammatiska fel utan att ändra sakinnebörden.'),
}
result=[]
for row in rows:
 source=row['source']['other'];target,rationale=fixes.get(source,(row['target'],'Radgranskad mot källtext, utvecklarkommentar och webbläsartilläggets UI-kontext. Befintlig svenska är korrekt; terminologi och platshållare bevaras.'))
 assert set(target)==set(row['source']);result.append({**row,'target':target,'review_decision':'correct' if target!=row['target'] else 'retain','review_rationale':rationale,'verified_readback':False})
assert set(fixes)=={r['source']['other'] for r in result if r['review_decision']=='correct'}
out={'project':'Nextcloud Passman WebExtension','resource':'passman-webextension','resource_id':'o:nextcloud:p:nextcloud:r:passman-webextension','review_date':'2026-12-14','batch_number':5,'row_count':len(result),'form_count':sum(len(r['source']) for r in result),'rows':result}
(p/'passman-webextension-reviewed-batch-005-proposals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print('reviewed',len(result),'rows; corrections',sum(r['review_decision']=='correct' for r in result))
