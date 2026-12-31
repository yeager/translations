import json,pathlib
r=pathlib.Path(__file__).parent
read=lambda f:json.loads((r/f).read_text())
write=lambda f,v:(r/f).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
sv=read('sv-common.json'); en=read('source-en.json'); ledger=read('ledger.json')
fix={
 'resources.load':'Belastning',
 'pihole.gravity':'Domäner i spärrlistan',
 'pihole.blocked':'Blockerade förfrågningar',
 'pangolin.in':'Inkommande',
 'pangolin.out':'Utgående',
 'glances.write':'Skrivet',
 'widget.missing_type':'Widgettyp saknas: {{type}}',
}
rows=[]
for key,new in fix.items():
 parts=key.split('.'); a=sv; b=en
 for part in parts[:-1]:a=a[part];b=b[part]
 old=a[parts[-1]]; a[parts[-1]]=new
 rows.append(dict(key=key,source=b[parts[-1]],before=old,after=new))
 entry=next((x for x in ledger if x['key']==key),None)
 if entry: entry['after']=new
 else:
  base=read('base-sv.json')
  for part in parts[:-1]:base=base[part]
  ledger.append(dict(key=key,source=b[parts[-1]],before=base[parts[-1]],after=new))
write('sv-common.json',sv);write('ledger.json',ledger);write('context-changes.json',rows)
