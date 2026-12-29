import json,pathlib,shutil,polib,yaml,re,collections
P=pathlib.Path
fix={
'darktable--darktable-ui':{
"you won't find headroom and friends any longer, instead in preferences/processing use:":'Du hittar inte längre headroom och tillhörande alternativ här. Använd i stället följande under inställningar/bearbetning:',
'$(DESCRIPTION) - description from metadata':'$(DESCRIPTION) – beskrivning från metadata',
'$(Xmp.dc.description) - description from metadata':'$(Xmp.dc.description) – beskrivning från metadata',
},
'helixscreen--helixscreen':{
'Shaking the {} axis':'Skakar {}-axeln',
'Toggle (fire-and-forget)':'Växla (utan att invänta svar)',
},
'openhangar--openhangar':{
'A logged arrival is presumed a full stop. Exclude touch-and-go, low approach or other arrivals that should not earn credit. Departures and landing totals alone do not earn stamps.':'En registrerad ankomst antas vara en landning med fullständigt stopp. Uteslut studslandningar, låganflygningar och andra ankomster som inte ska ge tillgodoräknande. Enbart avgångar och totalt antal landningar ger inga stämplar.',
'The GPS track counts touch-and-goes too, but only at fields where it also stood on the ground. Open the flight to check its landings, or dismiss this if the logbook is right.':'GPS-spåret räknar också studslandningar, men bara på flygfält där flygplanet även stod på marken. Öppna flygningen för att kontrollera landningarna eller avfärda detta om loggboken stämmer.',
'The GPS count includes touch-and-goes. The logbook is left as logged.':'GPS-räkningen omfattar studslandningar. Loggboken lämnas oförändrad.',
}}
root=P('aligned-candidates-468')
if root.exists():shutil.rmtree(root)
shutil.copytree('aligned-candidates-467',root)
log=[]
for project,m in fix.items():
 f=root/(project+'.jsonl');rows=[json.loads(l) for l in f.read_text().splitlines()]
 for src,t in m.items():
  hits=[r for r in rows if r['source']==[src]]
  assert len(hits)==1,(project,src[:40],len(hits))
  r=hits[0];log.append({'project':project,'source':src,'before':r['candidate'],'after':t})
  assert collections.Counter(re.findall(r'\{[^{}]*\}|\$\([^)]+\)',src))==collections.Counter(re.findall(r'\{[^{}]*\}|\$\([^)]+\)',t))
  r['candidate']=t;r['status']='locally_reviewed'
 f.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
h=yaml.safe_load(P('helixscreen-sv-context-465.yml').read_text())
h['translations'].update(fix['helixscreen--helixscreen'])
yaml.safe_dump(h,open('helixscreen-sv-context-468.yml','w'),allow_unicode=True,sort_keys=False,width=100000)
for name,file,key in [('darktable','darktable-context-457.po','darktable--darktable-ui'),('openhangar','openhangar-context-467.po','openhangar--openhangar')]:
 p=polib.pofile(file)
 for s,t in fix[key].items():
  e=[e for e in p if e.msgid==s];assert len(e)==1;e[0].msgstr=t
 p.save(name+'-context-468.po')
d=polib.POFile();d.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for x in log:d.append(polib.POEntry(msgid=x['source'],msgstr=x['after']))
d.save('mixed-delta-468.po')
P('mixed-review-468.json').write_text(json.dumps(log,ensure_ascii=False,indent=2))
P('mixed-468-text.txt').write_text('\n'.join(x['after'] for x in log)+'\n')
print('rättade',len(log))
