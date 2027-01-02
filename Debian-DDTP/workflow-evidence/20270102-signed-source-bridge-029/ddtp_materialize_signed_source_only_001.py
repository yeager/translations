#!/usr/bin/env python3
"""Materialize source-only, ranked local inputs. Never submits or approves."""
import csv,hashlib,json,sqlite3
from pathlib import Path
from ddtp_build_debian_fallback import ROOT,INDEX,verify_indexes,descriptions
from ddtp_build_ubuntu_archive_queue import build
from ddtp_offline_fallback import references
from ddtp_local_workbench import collapse,parts
from ddtp_local_translate import digest,RISK
from ddtp_content_scope import requires_scope_review
from ddtp_queue_correct_worker import sha

def main():
 verify_indexes()
 release=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
 with (ROOT/'.ddtp-current-popcon.tsv').open() as f:ranks=list(csv.DictReader(f,delimiter='\t'))
 by={}
 for r in sorted(ranks,key=lambda r:(int(r['popcon_rank']),r['paket'])):
  by.setdefault(r['beskrivnings_md5'],(int(r['popcon_rank']),r['paket']))
 source={}
 for filename in ('Translation-en.xz','Translation-contrib-en.xz'):
  for md,n,lines in descriptions(INDEX/filename):
   if not lines or not lines[0].startswith('Description-en: '):continue
   short,long=lines[0].split(': ',1)[1],'\n'.join(lines[1:])
   if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md:source[md]=(short,long)
 sv={m for m,_,_ in descriptions(INDEX/'Translation-sv.bz2')}
 with (ROOT/'ubuntu_debian_forky_kandidater.jsonl').open() as f:ubuntu,_=build(INDEX,ranks,map(json.loads,f))
 ub={r['description_md5'] for r in ubuntu}
 refs=references(ROOT)
 local={m for (m,n),(d,r) in refs.items() if m in source and collapse(d['original_short'])==collapse(source[m][0]) and list(map(collapse,d['original_paragraphs']))==parts(source[m][1])}
 db=sqlite3.connect((ROOT/'.ddtp-offline-review/queue.sqlite3').as_uri()+'?mode=ro',uri=True)
 queued=set()
 for n,s,c,raw in db.execute("select package,source,candidate,item from jobs where status!='superseded'"):
  r=json.loads(raw);m=r.get('description_md5')
  if m not in source or not r.get('candidate_short') or not r.get('candidate_long'):continue
  if sha(r['original_short'],r['original_long'])!=s or sha(r['candidate_short'],r['candidate_long'])!=c:continue
  if tuple(map(collapse,(r['original_short'],r['original_long'])))!=tuple(map(collapse,source[m])):continue
  queued.add(m)
 db.close()
 missing=(by.keys()&source.keys())-sv-ub-local-queued
 rows=[]
 for md in sorted(missing,key=lambda m:(by[m][0],by[m][1],m)):
  short,long=source[md]
  if requires_scope_review(short,long) or RISK.search(' '.join((short,long))) or len(short)+len(long)>12000:continue
  rank,name=by[md];paragraphs=parts(long)
  rows.append(dict(package=name,popcon_rank=rank,description_md5=md,original_short=short,
   original_long=long,original_paragraphs=paragraphs,source_sha256=sha(short,long),
   input_sha256=digest([short,*paragraphs]),release_sha256=release,
   provenance='signed Debian forky Translation-en or contrib Translation-en',
   language_checked=False,second_pass_checked=False,live_source_checked=False,
   advisory_only=True,submitted=False,approved=False))
 if len(rows)!=173:raise ValueError(f'Coverage changed: expected 173, found {len(rows)}; re-audit before materializing')
 out=ROOT/'DDTP-signed-source-only-173-input-001.json'
 with out.open('x') as f:json.dump(rows,f,ensure_ascii=False,indent=2);f.write('\n')
 manifest=dict(input=out.name,input_sha256=hashlib.sha256(out.read_bytes()).hexdigest(),
  release_sha256=release,rows=len(rows),scope='Current Popcon-ranked signed Forky English descriptions without exact Ubuntu, fallback-model or queue candidates',
  provenance_indexes=['Translation-en.xz','Translation-contrib-en.xz'],excluded_scope_or_risk_or_oversized=True,
  source_binding='Per-row signed Description-md5 and SHA256 of exact English short and long; input_sha256 binds collapsed paragraphs',
  submission=False,approval=False)
 with out.with_name(out.stem+'-manifest.json').open('x') as f:json.dump(manifest,f,indent=2);f.write('\n')
 print(json.dumps(manifest))
if __name__=='__main__':main()
