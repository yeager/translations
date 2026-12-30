#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 365."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-365.json'
SOURCE_HASH='1bfe7bc36324cdf281e752cf7d9eecc7c51a555b53fc6b3213b18feac1c032af'
REVIEW={'libgtk-nocsd0': ('Bibliotek för att stänga av GTK:s klientdekorationer', ['libgtk-nocsd är ett litet bibliotek som kan förladdas med LD_PRELOAD (LD_PRELOADable) och används för att stänga av klientdekorationerna (CSD) i GTK3, GTK4 och libadwaita. GTK:s klientdekorationer och rubrikfält gör att program visas eller fungerar dåligt med vissa fönsterhanterare och skrivbord andra än GNOME.', 'Detta bibliotek stänger av klientdekorationerna och återställer serverdekorationer och fönsterhantering. Biblioteket är avstängt i GNOME.', 'Detta paket innehåller ett utdrag för en miljövariabel som automatiskt laddar biblioteket för alla användarprocesser. Om det inte önskas, skapa en tom fil /etc/environment.d/50-gtk-nocsd.conf för att stänga av det för alla eller ~/.config/environment.d/50-gtk-nocsd.conf för att stänga av det för en enskild användare.'], 'Compared GTK versions and configuration paths.')}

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
   row=draft(dict(raw,local_short=short,local_paragraphs=paragraphs))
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
