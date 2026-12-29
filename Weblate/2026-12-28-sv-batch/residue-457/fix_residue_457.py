import json,pathlib,shutil,polib,yaml,re,collections
P=pathlib.Path
risk=json.loads(P('residue-456.json').read_text())
fix={
0:'använd alltid LittleCMS 2 för att tillämpa färgprofilen för utdata',
1:'Grad av överensstämmelse för att ta med taggen i förslagslistan. 0: alla associerade taggar, 99: 99 % matchande associerade taggar, 100: inga matchande taggar, visa bara de senaste (snabbare)',
2:'Inget väntar på att sparas.',
3:'Skrivaren ser ut att vara en {} (säkerhet {} %), men är inställd som {}. En felaktig typ gör att fel alternativ och förinställningar används före utskrift.',
4:'Inte sparat. Inget material valdes.',
34:'Raderade $1 kB av flashminnet <span class="message-positive">utan fel</span>',
}
out=P('aligned-candidates-457')
if out.exists():shutil.rmtree(out)
shutil.copytree('aligned-candidates-453',out)
log=[];deltas={}
for i,t in fix.items():
 x=risk[i];project=x['project'];f=out/(project+'.jsonl')
 rows=[json.loads(l) for l in f.read_text().splitlines()]
 m=[r for r in rows if r['context']==x['context'] and ' '.join(r['source'])==x['source'] and r['candidate']==x['target']]
 assert len(m)==1,(i,len(m))
 r=m[0];r['candidate']=t;r['status']='locally_reviewed'
 f.write_text(''.join(json.dumps(z,ensure_ascii=False)+'\n' for z in rows))
 log.append({'project':project,'context':x['context'],'source':x['source'],'before':x['target'],'after':t})
 deltas.setdefault(project,[]).append((x['source'],t))
rx=re.compile(r'\{[^{}]*\}|\$\d+|%(?:\([^)]+\))?(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.\d+)?[diuoxXfFeEgGaAcspn%]|</?\w+[^>]*>')
for x in log:assert collections.Counter(rx.findall(x['source']))==collections.Counter(rx.findall(x['after'])),x['source'][:30]
h=yaml.safe_load(P('helixscreen-sv-context-455.yml').read_text())
for s,t in deltas['helixscreen--helixscreen']:h['translations'][s]=t
yaml.safe_dump(h,open('helixscreen-sv-context-457.yml','w'),allow_unicode=True,sort_keys=False,width=100000)
for project,src,dest in [('darktable--darktable-ui','darktable-context-448.po','darktable-context-457.po'),('rotorflight--rotorflight-configurator','rotorflight-format-checked-fuzzy.po','rotorflight-context-457.po')]:
 p=polib.pofile(src);d=polib.POFile();d.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
 for s,t in deltas[project]:
  m=[e for e in p if e.msgid==s];assert len(m)==1,(project,s[:40],len(m))
  m[0].msgstr=t;d.append(polib.POEntry(msgid=s,msgstr=t))
 p.save(dest);d.save(project.split('--')[0]+'-delta-457.po')
d=polib.POFile();d.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for s,t in deltas['helixscreen--helixscreen']:d.append(polib.POEntry(msgid=s,msgstr=t))
d.save('helixscreen-delta-457.po')
P('residue-fixes-457.json').write_text(json.dumps(log,ensure_ascii=False,indent=2))
P('residue-457-text.txt').write_text('\n'.join(x['after'] for x in log)+'\n')
print('rättade',len(log))
