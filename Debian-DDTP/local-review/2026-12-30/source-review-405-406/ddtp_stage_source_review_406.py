#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 406."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-406.json'
SOURCE_HASH='b2b0756058aa014c3b99e440130eb61db3ec9af4aec089f8d8f96402ba1f00d9'
REVIEW={'ifupdown-ng': ('Verktyg för att konfigurera nätverksgränssnitt', ['ifupdown-ng är ett verktyg för att konfigurera nätverksgränssnitt som till stor del är kompatibelt med Debian ifupdown, BusyBox ifupdown och Cumulus Networks ifupdown2.', 'Det är avsett som en direkt ersättning för alla de nämnda programsviterna och tillhandahåller de välkända verktygen ifup, ifdown och ifquery samt ifctrstat för att fråga efter gränssnittsstatistik via kommandoradsgränssnittet (CLI).', 'ifupdown-ng kan hantera beroenden mellan gränssnitt (fysiska, bond, vlan, bryggor med mera) för att konfigurera dem i en meningsfull ordning oberoende av deras ordning i konfigurationsfilerna.', 'ifupdown-ng stöder för närvarande B.A.T.M.A.N. adv., bonding, bryggor, MPLS, PPP, vanliga tunnlar och wireguard, VLAN, VRF, VXLAN samt inställning av maskinvaru- och drivrutinsparametrar med ethtool.'], 'Compared compatibility, dependency ordering and interfaces.')}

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
