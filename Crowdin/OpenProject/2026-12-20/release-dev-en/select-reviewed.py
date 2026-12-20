exec(open(__file__.replace('select-reviewed.py','upload-legacy.py')).read().split("changes=json.loads")[0])
changes=json.loads((D/'review-legacy.json').read_text());receipts=json.loads((D/'legacy-receipts.json').read_text());out=[]
for x in receipts:
 sid=x['request']['stringId'];tid=x['id']
 c,r=call('POST','/approvals',{'translationId':tid});time.sleep(1)
 rc,rr=call('GET',f'/approvals/{r["data"]["id"]}');assert rr['data']['translationId']==tid
 out.append({'stringId':sid,'translationId':tid,'approvalId':r['data']['id'],'write':c,'read':rc});time.sleep(1)
 (D/'legacy-approvals.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Selected',len(out))
