#!/usr/bin/env python3
"""Correct high-priority offline drafts against their signed English source."""
import json,re,textwrap
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'libtinfo6':('Delat terminfobibliotek på låg nivå för terminalhantering',[
  'Funktionerna i ncurses-biblioteket är en terminaloberoende metod för att uppdatera teckenskärmar med rimlig optimering.',
  'Detta paket innehåller det delade terminfo-biblioteket på låg nivå.'
 ],'Corrected ncurses terminology and terminal screen wording.'),
 'libatomic1':('Stödbibliotek med inbyggda __atomic-funktioner',[
  'Bibliotek med inbyggda __atomic-funktioner. När ett atomärt anrop inte kan omvandlas till låsfria instruktioner gör GCC anrop till detta bibliotek.'
 ],'Corrected the mistranslated atomic call and preserved GCC identifiers.'),
 'libjpeg62-turbo':('libjpeg-turbo JPEG-bibliotek för körning',[
  'JPEG-biblioteket libjpeg-turbo är ett bibliotek för hantering av JPEG-filer.',
  'libjpeg-turbo är en JPEG-bildkodek som använder SIMD-instruktioner (MMX, SSE2, NEON) för att påskynda grundläggande JPEG-komprimering och dekomprimering på x86-, x86-64- och ARM-system. JPEG-biblioteket libjpeg-turbo är API- och ABI-kompatibelt med IJG:s JPEG-bibliotek.',
  'Detta paket innehåller det delade biblioteket för körning.'
 ],'Corrected codec, runtime and API/ABI compatibility wording.'),
 'libssl3t64':('Verktygslåda för Secure Sockets Layer – delade bibliotek',[
  'Detta paket ingår i OpenSSL-projektets implementation av de kryptografiska protokollen SSL och TLS för säker kommunikation via internet.',
  'Det tillhandahåller de delade biblioteken libssl och libcrypto.'
 ],'Corrected implementation and cryptographic protocol wording.'),
 'libdrm2':('Gränssnitt från användarrymden till kärnans DRM-tjänster – körning',[
  'Detta bibliotek implementerar gränssnittet från användarrymden till kärnans DRM-tjänster. DRM står för Direct Rendering Manager, som är kärndelen av Direct Rendering Infrastructure (DRI). DRI används för närvarande på Linux för att tillhandahålla hårdvaruaccelererade OpenGL-drivrutiner.',
  'Detta paket tillhandahåller körmiljön för libdrm.'
 ],'Corrected the kernel interface and DRI terminology.'),
 'libusb-1.0-0':('USB-programmeringsbibliotek för användarrymden',[
  'Bibliotek för att programmera USB-program utan kunskap om Linuxkärnans interna funktioner.',
  'Detta paket innehåller det som behövs för att köra program som använder biblioteket.'
 ],'Translated Linux kernel internals completely.')
}

def main():
 db=connect(); changed=[]
 with db:
  for name,(short,paras,note) in REVIEWS.items():
   row=db.execute("SELECT source,candidate,release,item FROM jobs WHERE package=? AND status IN ('model_pending','needs_check','qa_pending') ORDER BY rank LIMIT 1",(name,)).fetchone()
   if not row:continue
   source,old,release,raw=row;r=json.loads(raw)
   assert sha(r['original_short'],r['original_long'])==source
   assert len(re.split(r'\n[ \t]*\.[ \t]*\n',r['original_long'].strip()))==len(paras)
   long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
       break_long_words=False,break_on_hyphens=False) for p in paras)
   r.update(candidate_short=short,candidate_long=long,local_source_comparison_note=note,
            advisory_only=True,language_checked=False,second_pass_checked=False)
   new=candidate_sha(r)
   if new==old or structure_issues(r['original_long'],long):raise ValueError(name)
   flags=triage(r)['issues']
   if flags:raise ValueError((name,flags))
   db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=?",(name,source,old))
   db.execute('INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status) VALUES(?,?,?,?,?,?,?)',
      (name,source,new,r['popcon_rank'],release,json.dumps(r,ensure_ascii=False),'qa_pending'))
   changed.append(dict(package=name,source_sha256=source,previous_candidate_sha256=old,
                       candidate_sha256=new,note=note))
 write_json(ROOT/'DDTP-offline-priority-corrections-003.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
