#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 391."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-391.json'
SOURCE_HASH='9cb19aa33f0f325947dd1a724906c5490fb7562f2a7721294e1fe9b11a88481c'
REVIEW={'libgl2ps-dev': ('Bibliotek för högkvalitativ vektorutmatning i OpenGL-program – utvecklingsfiler', ['GL2PS är ett C-bibliotek som ger högkvalitativ vektorutmatning för alla OpenGL-program. Den främsta skillnaden mellan GL2PS och liknande bibliotek är användningen av sorteringsalgoritmer som kan hantera skärande och utdragna polygoner samt icke-mångfaldiga objekt. GL2PS tillhandahåller avancerad jämn skuggning och textrendering, borttagning av osynliga primitiver, blandad vektor- och bitmappsutmatning med mera.', 'GL2PS kan för närvarande skapa filer i PostScript (PS), Encapsulated PostScript (EPS), Portable Document Format (PDF) och Scalable Vector Graphics (SVG), liksom LaTeX-filer (LATEX i källtexten) för textfragment. GL2PS har också begränsat experimentellt stöd för Portable LaTeX Graphics (PGF). Att lägga till nya vektorformat för utmatning bör vara relativt enkelt. Du kan också använda programmet pstoedit för att omvandla PostScript-filer som GL2PS genererat till många andra vektorformat såsom xfig, cgm och wmf.', 'Detta paket innehåller utvecklingsfilerna som behövs för att kompilera program som använder libgl2ps-API:et.'], 'Compared geometry, rendering and output formats.')}

def main():
 if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=SOURCE_HASH:
  raise ValueError('Reviewed snapshot changed')
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
  jobs=[]
  for raw in json.loads(SOURCE.read_text()):
   name=raw['package']
   if name not in REVIEW or name in staged:continue
   short,paragraphs,note=REVIEW[name]
   row=draft(dict(raw,status="language_review",local_short=short,local_paragraphs=paragraphs))
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Assistentens direkta källjämförelse. '+note,
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   stage(jobs)
   for _,entry in jobs:append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
