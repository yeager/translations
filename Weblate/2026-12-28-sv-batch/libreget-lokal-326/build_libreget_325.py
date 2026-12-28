import json,re,polib
a=json.load(open('libreget-324-pending.json'))
fix={'nami.content_highlights':'Höjdpunkter','nami.stage_highlights':'Höjdpunkter',
'tracking.status.picked_up':'Inlämnat','study.library.telegram.online':'Online',
'study.library.telegram.bulk_bookmark':'Favoritmarkera','study.library.telegram.filter_round_voice':'Röstmeddelanden'}
done=[];pending=[]
for i,x in enumerate(a):
 # The first 21 entries include ambiguous technical and credential-related controls.
 if i>=21:
  t=fix.get(x['key'],x['candidate'])
  pat=lambda s:sorted(re.findall(r'\{\{[^{}]+\}\}|(?<!\{)\{[^{}]+\}(?!\})|%\(\w+\)s',s))
  assert pat(x['source'])==pat(t)
  done.append(dict(x,translation=t,review='context-reviewed-local'))
 else:pending.append(x)
for name,data in [('reviewed',done),('pending',pending)]:
 json.dump(data,open('libreget-325-'+name+'.json','w'),ensure_ascii=False,indent=2)
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for x in done:p.append(polib.POEntry(msgctxt=x['key'],msgid=x['source'],msgstr=x['translation']))
p.save('libreget-325-reviewed.po');print(len(done),len(pending))
