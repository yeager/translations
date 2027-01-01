from pathlib import Path
import polib,json,os,sys,re,collections
p=Path(__file__).resolve().parent
src=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(src));changes=[]
rules=[
 ('We only just learned of this, although the study was actually conducted in 2017.',
  'att F-Droid saknar skadlig programvara',
  'att inga skadliga program har hittats i F-Droid'),
 ('The main reason why we undertook this migration is to improve our',
  'att förbättra vår ”[bussfaktor]',
  'att höja vår ”[bussfaktor]'),
]
for prefix,before,after in rules:
 entries=[e for e in po if e.msgid.startswith(prefix) and not e.obsolete]
 assert len(entries)==1
 e=entries[0]
 if after in e.msgstr:continue
 assert before in e.msgstr
 t=e.msgstr.replace(before,after)
 if prefix.startswith('The main reason') and e.msgid.rstrip().endswith(':') and not t.rstrip().endswith(':'):t=t.rstrip()+':'
 assert collections.Counter(re.findall(r'https?://[^)\s]+',e.msgstr))==collections.Counter(re.findall(r'https?://[^)\s]+',t))
 changes.append({'source':e.msgid,'before':e.msgstr,'after':t});e.msgstr=t
if not changes:print('Already applied');raise SystemExit
assert len(changes)==2
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
q=polib.POFile();q.metadata=po.metadata
for e in po:
 if any(e.msgid==c['source'] for c in changes):q.append(e)
q.save(str(p/'focused.po'))
(p/'focused.txt').write_text('\n'.join(e.msgstr for e in q)+'\n')
po.save(str(p/'candidate.po'))
if '--apply' in sys.argv:
 tmp=src.with_suffix('.tmp');tmp.write_bytes((p/'candidate.po').read_bytes());os.replace(tmp,src)
print('Prepared',len(changes))
