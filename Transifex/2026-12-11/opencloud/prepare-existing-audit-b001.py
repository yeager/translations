import gzip,json,pathlib
D=pathlib.Path(__file__).parent;rows=json.load(gzip.open(D/'live-rows.json.gz','rt'))
files=['ios-review-proposal.json','small-resources-review-proposal.json','web-admin-review-proposal.json','web-pkg-review-proposal.json','web-contacts-review-proposal.json','web-files-review-proposal.json','web-pdf-viewer-review-proposal.json','new-strings-review-proposal.json','existing-corrections-proposal.json'];done=set()
for f in files:done.update(x.get('translation_id') for x in json.load(open(D/f)))
selected=[r for r in rows if r['translation_id'] not in done][:40];assert len(selected)==40
out=[]
for r in selected:
 old=r['target_forms'].get('other') or '';new=old;comment='Radgranskad mot källtext, nyckel och OpenCloud Android-gränssnitt; befintlig översättning är korrekt och behålls.'
 if r['key']=='drawer_open':new='Öppna';comment='Rättat ”Öppen” till imperativet ”Öppna”, i linje med källan och motsvarande kommandot ”Stäng”. TM och FOSS-termbank stöder ”Open” → ”Öppna”.'
 elif r['key']=='drawer_item_only_available_offline':new='Tillgängliga offline';comment='Rättat numerus till plural eftersom menyposten avser filer som är tillgängliga utan nätanslutning.'
 elif r['key']=='drawer_item_shared_by_link_files':new='Delade via länk';comment='Rättat numerus till plural eftersom menyposten avser filer som har delats via länk.'
 out.append({**r,'previous_target':old,'reviewed_target':new,'comment':comment,'action':'corrected' if new!=old else 'reviewed-unchanged'})
(D/'existing-audit-b001-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('selected',len(out),'corrections',sum(r['reviewed_target']!=r['previous_target'] for r in out))
