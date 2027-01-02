#!/usr/bin/env python3
"""Split source-only inputs into package-unique local translation shards."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def sha(raw):return hashlib.sha256(raw).hexdigest()
def main():
 path=ROOT/'DDTP-signed-source-only-173-input-001.json'
 raw=path.read_bytes();manifest=json.loads(path.with_name(path.stem+'-manifest.json').read_text())
 assert sha(raw)==manifest['input_sha256']
 shards=[];names=[]
 for row in json.loads(raw):
  i=next((i for i,n in enumerate(names) if row['package'] not in n),len(names))
  if i==len(names):names.append(set());shards.append([])
  names[i].add(row['package']);shards[i].append(row)
 proofs=[]
 for i,rows in enumerate(shards,1):
  p=ROOT/f'DDTP-signed-source-only-local-shard-{i:03d}.json'
  with p.open('x') as out:json.dump(rows,out,ensure_ascii=False,indent=2);out.write('\n')
  proofs.append(dict(file=p.name,sha256=sha(p.read_bytes()),rows=len(rows)))
 p=ROOT/'DDTP-signed-source-only-shards-001-manifest.json'
 with p.open('x') as out:json.dump(dict(source=path.name,source_sha256=sha(raw),shards=proofs),out,indent=2);out.write('\n')
 print([(p['file'],p['rows']) for p in proofs])
if __name__=='__main__':main()
