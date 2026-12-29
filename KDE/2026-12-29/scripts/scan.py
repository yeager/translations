#!/usr/bin/env python3
"""Audit the pinned KDE Swedish PO archives. Requires polib, l10n-lint, svlang and Hunspell."""
import argparse, bisect, collections, csv, gzip, hashlib, json, os, re, subprocess, sys, tarfile
import xml.etree.ElementTree as ET
from pathlib import Path
from functools import lru_cache

ROOT=Path(__file__).resolve().parent.parent
REV='32b5ed4c78bffe04056f48ac0a7a6c2c8ca976c2'
ARCHIVES={'trunk6/messages':'gui.tar.gz','trunk6/docmessages':'doc.tar.gz',
          'stable6':'stable6.tar.gz','trunk5':'trunk5.tar.gz','stable5':'stable5.tar.gz'}
def digest(b):return hashlib.sha256(b).hexdigest()
def dump(f,obj):f.write(json.dumps(obj,ensure_ascii=False,separators=(',',':'))+'\n')
def parse(raw):
 import polib
 text=raw.decode('utf-8-sig')
 # KDE has occasionally malformed continuations in obsolete entries.
 blocks=re.split(r'(\n[ \t]*\n)',text)
 text=''.join(re.sub(r'[^\n]', '', b) if re.search(r'^#~ msgid ',b,re.M) else b for b in blocks)
 return polib.pofile(text,wrapwidth=0)
def targets(e):
 if e.msgid_plural:
  return [(e.msgid if int(i)==0 else e.msgid_plural,t,str(i)) for i,t in sorted(e.msgstr_plural.items(),key=lambda x:int(x[0])) if t]
 return [(e.msgid,e.msgstr,'')] if e.msgstr else []
def words(s):
 s=re.sub(r'<[^>]*>|https?://\S+|%\w+|\{[^}]*\}|&\w+;', ' ',s)
 return set(w.lower() for w in re.findall(r'[A-Za-zÅÄÖåäöÉé]+',s)
            if len(w)>=4 and not w.isupper() and not re.search(r'[a-zåäö][A-ZÅÄÖ]',w))
def extract():
 (ROOT/'catalogs').mkdir(exist_ok=True)
 seen={}; manifest=[]; counts=collections.Counter(); vocabulary=set()
 for scope,archive in ARCHIVES.items():
  with tarfile.open(ROOT/'sources'/archive,'r|gz') as t:
   for m in t:
    if not m.isfile() or not m.name.endswith('.po'):continue
    match=re.search(r'/(trunk[56]|stable[56])/(messages|docmessages)/(.+\.po)$',m.name)
    if not match:continue
    branch,kind,path=match.groups()
    raw=t.extractfile(m).read(); h=digest(raw); logical=f'{branch}/{kind}/{path}'
    manifest.append(dict(path=logical,sha256=h)); counts[f'{branch}/{kind}']+=1
    if h in seen:continue
    seen[h]=logical
    (ROOT/'catalogs'/f'{h}.po').write_bytes(raw)
    try: po=parse(raw)
    except Exception as e:
     print('Parse failure',logical,str(e),flush=True);continue
    for e in po:
     if e.obsolete or not e.msgid:continue
     for _,target,_ in targets(e):vocabulary.update(words(target))
 with gzip.open(ROOT/'catalog-manifest.jsonl.gz','wt',encoding='utf8') as f:
  for row in sorted(manifest,key=lambda x:x['path']):dump(f,row)
 (ROOT/'unique-paths.json').write_text(json.dumps(list(seen.items()),ensure_ascii=False,indent=2))
 (ROOT/'inventory.json').write_text(json.dumps({'catalogs':len(manifest),'unique_catalogs':len(seen),'by_scope':dict(counts)},indent=2)+'\n')
 (ROOT/'words.txt').write_text('\n'.join(sorted(vocabulary))+'\n')
 with (ROOT/'words.txt').open() as inp, (ROOT/'misspelled.txt').open('w') as out:
  subprocess.run(['hunspell','-d','sv_SE','-l'],stdin=inp,stdout=out,check=True)
 print('Extracted',len(manifest),'catalogs;',len(seen),'unique;',len(vocabulary),'word types',flush=True)

LINTER=STYLE=ANGL=None
TM=TERMS=MISS=PATHS=None
def init():
 global LINTER,STYLE,ANGL,TM,TERMS,MISS,PATHS
 sys.path.insert(0,'/usr/share/svlang')
 from l10n_lint import L10nLinter
 from svlang.checkers.skrivregler import SkrivreglerChecker
 from svlang.checkers.svengelska import SvengelskaChecker
 LINTER=L10nLinter(config={'language':'sv'})
 STYLE=SkrivreglerChecker(); ANGL=SvengelskaChecker()
 MISS=set((ROOT/'misspelled.txt').read_text().splitlines())
 TM=collections.defaultdict(set)
 for _,elem in ET.iterparse(ROOT/'sv-kde.tmx',events=('end',)):
  if elem.tag=='tu':
   segs={x.get('{http://www.w3.org/XML/1998/namespace}lang'):x.findtext('seg','') for x in elem.findall('tuv')}
   if segs.get('en') and segs.get('sv') and elem.find("./prop[@type='x-gettext-fuzzy']") is None:
    TM[segs['en']].add(segs['sv'])
   elem.clear()
 TERMS=collections.defaultdict(list)
 with open('/usr/share/swedish-foss-terminology/termbank-flat.csv',newline='',encoding='utf8') as f:
  for row in csv.DictReader(f):
   try:confidence=float(row['confidence'])
   except (ValueError,TypeError):continue
   source=row['source']; target=row['canonical']
   if confidence>=.95 and source and target and len(source)<=80:
    TERMS[source].append((target,confidence))
 PATHS=dict(json.loads((ROOT/'unique-paths.json').read_text()))
@lru_cache(maxsize=60000)
def language(target):
 # Markup and code are excluded from text-only language checks.
 clean=re.sub(r'<[^>]*>|https?://\S+|\{[^}]*\}|%\d+|%\([^)]+\)[a-zA-Z]',' ',target)
 if not re.search('[A-Za-zÅÄÖåäö]',clean):return [],[],[]
 style=[{'rule':i.rule,'word':i.word,'suggestion':i.suggestion} for i in STYLE.check(clean)]
 angl=[{'word':i.word,'suggestion':i.suggestion} for i in ANGL.check(clean)]
 miss=sorted(words(clean)&MISS)
 return style,angl,miss

def scan(item):
 h,path=item; raw=(ROOT/'catalogs'/f'{h}.po').read_bytes()
 rows=[]; stats=collections.Counter(catalogs=1)
 try:po=parse(raw)
 except Exception as e:return h,path,[{'tool':'parse','error':str(e)}],dict(stats)
 # Native gettext checks preserve catalog format flags.
 p=subprocess.run(['msgfmt','--check','--output-file=/dev/null','-'],input=raw,capture_output=True)
 if p.returncode:
  rows.append({'tool':'msgfmt','diagnostic':p.stderr.decode('utf8','replace')})
 try:
  lint=LINTER.lint_file(path,raw.decode('utf-8-sig'))
  stats['lint_entries']=lint.entries_checked
  for i in lint.issues:
   row=i.to_dict(); row.pop('file',None)
   rows.append({'tool':'l10n-lint',**row})
   stats['lint_'+row['severity']]+=1
 except Exception as e:rows.append({'tool':'l10n-lint','error':str(e)})
 for e in po:
  if e.obsolete or not e.msgid:continue
  stats['messages']+=1
  if e.fuzzy:stats['fuzzy_messages']+=1
  pairs=targets(e)
  if not pairs:stats['empty_messages']+=1
  for source,target,plural in pairs:
   stats['target_forms']+=1
   base={'line':e.linenum,'source':source,'target':target,'context':e.msgctxt or '',
         'fuzzy':bool(e.fuzzy),'plural':plural}
   style,angl,miss=language(target)
   if style:rows.append({'tool':'svlang-style',**base,'issues':style});stats['style_forms']+=1
   if angl:rows.append({'tool':'svlang-anglicisms',**base,'issues':angl});stats['anglicism_forms']+=1
   if miss:rows.append({'tool':'hunspell-sv',**base,'words':miss});stats['spelling_forms']+=1
   if e.fuzzy:continue
   alternatives=sorted(TM.get(source,set())-{target})
   if alternatives and target not in TM.get(source,set()):
    rows.append({'tool':'swedish-tm',**base,'alternatives':alternatives[:3]})
    stats['tm_forms']+=1
   terms=[{'canonical':t,'confidence':c} for t,c in TERMS.get(source,[]) if t.casefold()!=target.casefold()]
   if terms and not any(t.casefold()==target.casefold() for t,c in TERMS.get(source,[])):
    rows.append({'tool':'swedish-foss-terminology',**base,'candidates':terms[:3]})
    stats['terminology_forms']+=1
 return h,path,rows,dict(stats)

def main():
 ap=argparse.ArgumentParser();ap.add_argument('stage',choices=['extract','scan']);ap.add_argument('--workers',type=int,default=4);a=ap.parse_args()
 if a.stage=='extract':extract();return
 import multiprocessing as mp
 # Load reference data before fork to share read-only pages.
 init()
 tasks=list(PATHS.items()); total=collections.Counter()
 out=ROOT/'findings';out.mkdir(exist_ok=True)
 with mp.get_context('fork').Pool(a.workers) as pool:
  stream=None
  for n,(h,path,rows,stats) in enumerate(pool.imap(scan,tasks,chunksize=1)):
   if n%100==0:
    if stream:stream.close()
    stream=gzip.open(out/f'part-{n//100:04d}.jsonl.gz','wt',encoding='utf8',compresslevel=6)
   dump(stream,{'sha256':h,'path':path,'stats':stats})
   for row in rows:dump(stream,{'sha256':h,'path':path,**row})
   total.update(stats)
   if n%100==99:print(n+1,'/',len(tasks),flush=True)
  if stream:stream.close()
 (ROOT/'scan-summary.json').write_text(json.dumps(dict(total),indent=2)+'\n')
 print('Done',dict(total),flush=True)
if __name__=='__main__':main()
