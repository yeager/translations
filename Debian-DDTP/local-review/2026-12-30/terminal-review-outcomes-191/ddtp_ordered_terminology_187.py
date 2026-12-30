#!/usr/bin/env python3
"""Apply documented source comparisons after each preceding live review."""
import json, subprocess, sys, time
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha
ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-owner-live-language-audit-185.json'
NOTES={
 'axel':{
  'libedataserverui4-1.0-0t64':'Checked the named Evolution Data Server, calendar and address book, and GTK4 UI utility library.',
  'xfce4-power-manager-data':'Checked architecture-independent files, battery and AC profiles, DPMS and CPU frequency.',
  'network-manager-applet':'Checked nm-applet as the notification-area GTK GUI and all listed network types and VPN integration.'},
 'alma':{
  'libedataserverui4-1.0-0t64':'Compared the two paragraphs again for calendar and address-book management and the GTK4 interface library.',
  'xfce4-power-manager-data':'Compared the Swedish text again for laptop power modes, desktop settings and architecture-independent files.',
  'network-manager-applet':'Compared the Swedish description again for device and connection management, VPNs and the nm-applet interface.'}}
def receipt(path,name,source,candidate,account,before):
 if not path.exists():return False
 for line in path.read_text().splitlines():
  r=json.loads(line)
  if (r.get('package')==name and r.get('source_sha256')==source
      and r.get('candidate_sha256')==candidate and r.get('account')==account
      and r.get('status')=='reviewed' and r.get('owner')=='yeager'
      and r.get('review_count_before')==before and r.get('review_count_after')==before+1):return True
 return False
def published(path,name,source,candidate):
 if not path.exists():return False
 return any(r.get('package')==name and r.get('source_sha256')==source
   and r.get('candidate_sha256')==candidate and r.get('status')=='published'
   and r.get('description_id') for r in map(json.loads,path.read_text().splitlines()))

def main():
 rows={r['package']:r for r in json.loads(BATCH.read_text())}
 ordered=ROOT/'DDTP-assistent-ordered-reviews-001.jsonl'
 for name in NOTES['axel']:
  r=rows[name]; s=r['source_sha256']; c=candidate_sha(r)
  for account,prev,log,before in [
   ('axel','malin',ROOT/'DDTP-documented-malin-reviews.jsonl',0),
   ('alma','axel',ordered,1)]:
   if not receipt(log,name,s,c,prev,before):
    print(name,'awaiting',prev,'receipt',flush=True);break
   expected=before+1
   if receipt(ordered,name,s,c,account,expected):continue
   notes=ROOT/f'DDTP-terminology-{name}-{account}-187.json'
   notes.write_text(json.dumps({name:NOTES[account][name]},ensure_ascii=False)+'\n')
   subprocess.run([sys.executable,'ddtp_record_account_comparisons.py','--account',account,
      '--notes',str(notes),'--review-batch',str(BATCH),'--resolve-reviewed-holds'],cwd=ROOT,check=True)
   subprocess.run([sys.executable,'-u','ddtp_ordered_model_worker.py','--account',account,
      '--package',name,'--phase','apply','--limit','1'],cwd=ROOT,check=True)
   if published(ordered,name,s,c):
    print(name,'public readback verified; further review unnecessary',flush=True);break
   if not receipt(ordered,name,s,c,account,expected):
    print(name,account,'receipt not verified',flush=True);break
   print(name,account,'review verified',flush=True)
   time.sleep(15)
if __name__=='__main__':main()
