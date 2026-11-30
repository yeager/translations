#!/usr/bin/env python3
"""Combine recent archived source snapshots with live Crowdin gap lookups."""
import csv,json,re
from pathlib import Path
ROOT=Path('/home/yeager/Dokument/ChatGPT/translations/Discourse/crowdin');OUT=ROOT/'original/discourse-tm-raw'
branches={(int(r['project_id']),int(r['branch_id'])):r for r in csv.DictReader((ROOT/'component-status.csv').open(encoding='utf-8')) if r.get('target_language_present')=='True'}
source={};origin={}
for d in sorted((ROOT/'original/batches').iterdir(),key=lambda p:p.name):
 if not d.is_dir():continue
 try:pid=json.load(open(d/'project.json'))['id'];bid=json.load(open(d/'branch.json'))['id']
 except (OSError,KeyError,TypeError):continue
 for f in d.glob('file-*-strings.json'):
  try:strings=json.load(open(f))
  except (OSError,json.JSONDecodeError):continue
  for s in strings:
   k=(pid,bid,s['id']);source[k]=s;origin[k]=d.name
# The large Core release file was refreshed live through Crowdin API.
cur=OUT/'project-4-branch-244-strings.json'
if cur.exists():
 for s in json.load(open(cur))['strings']:
  k=(4,244,s['id']);source[k]=s;origin[k]='live-2026-11-30'
# Fetch current source text only for translation IDs absent from local snapshots.
for item in json.load(open(ROOT/'reviews/discourse-release/2026-11-30/missing-sources-live.json')):
 s=item['source'];source[(s['projectId'],s['branchId'],s['id'])]=s;origin[(s['projectId'],s['branchId'],s['id'])]='live-2026-11-30'
# Check complete join before writing the 94 current branch snapshots.
missing=[]
for p in OUT.glob('project-*-branch-*.json'):
 if p.name.endswith('-strings.json'):continue
 d=json.load(open(p));pid=d['projectId'];bid=d['branchId']
 for t in d['translations']:
  if not t.get('isPreTranslated') and (pid,bid,t['stringId']) not in source:missing.append((pid,bid,t['stringId'],t.get('translationId')))
if missing:
 Path(ROOT/'reviews/discourse-release/2026-11-30/unresolved-source-joins.json').write_text(json.dumps(missing,indent=2)+'\n');raise SystemExit(f'{len(missing)} human translations still have no source')
for (pid,bid),meta in branches.items():
 strings=[s for (p,b,_),s in source.items() if p==pid and b==bid]
 # Branch 244's live response is the most current; other retained branch
 # records are the latest available project snapshots from 2026-11-29.
 live=(pid,bid)==(4,244)
 date='2026-11-30' if live else '2026-11-29 snapshot (latest local source capture)'
 out=OUT/f'project-{pid}-branch-{bid}-strings.json'
 out.write_text(json.dumps({'projectId':pid,'branchId':bid,'component':meta['component'],'branch':meta['branch'],'retrievedAt':date,'strings':strings},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'branches':len(branches),'sourceRecords':len(source),'liveReleaseCurrentStrings':sum(1 for k,v in origin.items() if v=='live-2026-11-30'),'humanTranslationSourceJoinsMissing':len(missing)},ensure_ascii=False,indent=2))
