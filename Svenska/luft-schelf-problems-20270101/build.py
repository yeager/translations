import json,re,polib
from pathlib import Path
from fluent.syntax import FluentParser,ast
p=Path(__file__).parent
rows=json.loads((p/'inventory.json').read_text())
edits={
 'cli-info-runs-after-review':'= Inte ännu. Tillägget behöver { $needs } och kan köras i { -luft } först när schelf.store har godkänt det.',
 'sandbox-unreadable':'= Luft kunde inte läsa vilka behörigheter appen har.',
}
notes={
 'cli-heading-appimages':'AppImages är formatets namn.',
 'cli-info-version':'Version är ett svenskt ord.',
 'cli-info-runs-after-review':'Tillägget anges som subjekt och båda Fluent-referenserna bevaras.',
 'developer-check-version':'Version är korrekt svensk benämning.',
 'developer-domain-placeholder':'Exempeldomänen bevaras.',
 'developer-stats-period':'Period är ett svenskt ord.',
 'developer-people-email-placeholder':'Exempeladressen bevaras.',
 'install-version':'Version och versionsvariabel bevaras.',
 'install-source-store':'Tjänstens namn bevaras.',
 'install-source-flathub':'Tjänstens namn bevaras.',
 'app-version':'Version är korrekt svensk benämning.',
 'category-network':'Internet är korrekt svensk benämning.',
 'category-system':'System är korrekt svensk benämning.',
 'source-store':'Tjänstens namn bevaras.',
 'source-flathub':'Tjänstens namn bevaras.',
 'permission-internet':'Internet är korrekt svensk benämning.',
 'extension-access-internet':'Internet är korrekt svensk benämning.',
 'source-trust-keys':'Kolon läggs till i båda pluralformerna inför nyckellistan.',
 'file-system':'System anger installation för hela datorn.',
 'sandbox-unreadable':'Luft anges som subjekt enligt källan.',
}
for r in rows:
 k=r['key']
 if k.startswith('developer-platform-'):notes[k]='Operativsystemets namn bevaras.'
assert set(notes)=={r['key'] for r in rows}
po=polib.POFile();po.metadata={'Project-Id-Version':'Luft Schelf flagged review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
changes=[];texts=[]
for r in rows:
 k=r['key'];src=r['body'];before=r['translation']['body'];after=edits.get(k,before)
 if k=='source-trust-keys':
  after='\n'.join(line+':' if line.endswith(('nyckeln','nycklar')) else line for line in before.splitlines())
  assert after.count(':')==2
 assert set(re.findall(r'\{\s*([$-][\w-]+)',src))==set(re.findall(r'\{\s*([$-][\w-]+)',after)),k
 for b in [src,after]:
  parsed=FluentParser().parse(k+' '+b).body
  assert len(parsed)==1 and isinstance(parsed[0],ast.Message),k
 changes.append({'key':k,'file':r['file'],'source':src,'before':before,'after':after,'decision':'edited' if after!=before else 'retained','reason':notes[k]})
 po.append(polib.POEntry(msgctxt=k,msgid=src[2:],msgstr=after[2:]));texts.append(after[2:])
po.save(str(p/'catalog.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(texts)+'\n')
print('Reviewed',len(changes),'edited',sum(c['decision']=='edited' for c in changes))
