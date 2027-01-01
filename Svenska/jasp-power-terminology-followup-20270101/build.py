from pathlib import Path
import polib,json,collections,re,hashlib
p=Path(__file__).parent
live=polib.pofile(str(p/'QML-live.po'))
candidate=polib.pofile(str(p/'candidate.po'))
idx=lambda p:{(e.msgctxt,e.msgid,e.msgid_plural):e for e in p if not e.obsolete}
a,b=idx(live),idx(candidate);by=collections.defaultdict(set)
for e in b.values():
 if e.translated() and not e.fuzzy:by[e.msgid].add(e.msgstr)
keys=json.loads((p/'new-sources.json').read_text());vals=(p/'new-sv.txt').read_text().splitlines();assert len(keys)==len(vals)==72
new=dict(zip(keys,vals));ledger=[];focus=polib.POFile();focus.metadata=live.metadata
for k,e in a.items():
 assert not e.msgstr and not e.fuzzy and not e.msgid_plural,k
 if k in b and b[k].translated() and not b[k].fuzzy:target=b[k].msgstr;origin='context'
 elif k[1] in by and len(by[k[1]])==1:target=next(iter(by[k[1]]));origin='source'
 else:target=new[k[1]];origin='new'
 assert target
 assert sorted(re.findall(r'%\d+|%[sdif]',k[1]))==sorted(re.findall(r'%\d+|%[sdif]',target)),k
 for sym in ('₀','₁','₂'):
  assert k[1].count(sym)==target.count(sym),(k,sym)
 e.msgstr=target
 ledger.append(dict(context=k[0],source=k[1],target=target,origin=origin))
 focus.append(polib.POEntry(msgctxt=k[0],msgid=k[1],msgstr=target))
live.save(str(p/'QML-merged.po'));focus.save(str(p/'catalog.po'))
(p/'changes.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
(p/'new-text.txt').write_text('\n'.join(x['target'] for x in ledger if x['origin']=='new')+'\n')
(p/'baseline.sha256').write_text(hashlib.sha256((p/'QML-live.po').read_bytes()).hexdigest()+'\n')
print(collections.Counter(x['origin'] for x in ledger))
