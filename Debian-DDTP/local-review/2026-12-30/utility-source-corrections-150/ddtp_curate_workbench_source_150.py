#!/usr/bin/env python3
"""Source-compared corrections for common compression and database libraries."""
import fcntl
import json
import textwrap
import time
from ddtp_workbench_semantic_stage import ROOT, LOG, complete_records, stage, source_held
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_current_submitted_revisions import current_submitted_index

TEXT = {
 'upower': ('Abstraktionslager för energihantering', [
  'upower tillhandahåller ett gränssnitt för att räkna upp systemets energikällor och styra den systemövergripande energihanteringen. Alla program kan komma åt tjänsten org.freedesktop.UPower på systemets meddelandebuss. Vissa åtgärder, till exempel att försätta systemet i viloläge, är begränsade med PolicyKit.'],
  'Compared power sources, system bus, suspend and PolicyKit.'),
 'node-cacache': ('Snabb, feltolerant och innehållsadresserbar diskcache utan dataantaganden', [
  'Modulen är ett Node.js-bibliotek för att hantera lokala nyckel- och innehållsadresserade cacher. Det är mycket snabbt, hanterar samtidiga operationer väl och lämnar aldrig ut skadade data, även om cachefilerna har skadats eller manipulerats.',
  'Det skrevs ursprungligen för att användas som npm:s lokala cache men kan lika enkelt användas fristående.',
  'Node.js är en händelsebaserad JavaScript-motor för serversidan.'],
  'Compared content addressing, concurrency, integrity and Node.js description.'),
 'python3-simplejson': ('Enkel, snabb och utbyggbar JSON-kodare och -avkodare för Python 3.x', [
  'simplejson är en enkel, snabb, komplett, korrekt och utbyggbar kodare och avkodare för JSON <http://json.org>.',
  'Kodaren kan utökas genom att skapa en underklass för att serialisera i alla slags situationer, utan särskilt stöd från objekten som ska serialiseras (ungefär som pickle).',
  'Avkodaren kan hantera inkommande JSON-strängar med valfri angiven teckenkodning (UTF-8 som standard).',
  'simplejson är den externt underhållna utvecklingsversionen av json-biblioteket som ingår i Python 2.6 och Python 3.0, men behåller bakåtkompatibilitet med Python 2.5.',
  'Detta paket innehåller modulen för Python 3.x.'],
  'Compared encoder subclassing, pickle, encoding and Python versions.'),
 'python3-locket': ('Filbaserade lås för Python 3 för Linux och Windows', [
  'Locket implementerar ett lås som kan användas av flera processer om de använder samma sökväg.',
  'Detta innehåller versionen för Python 3.'],
  'Compared shared path, process locking and Python version.')
}

def main():
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock, fcntl.LOCK_EX)
  receipts,_ = current_submitted_index(ROOT)
  assert not any(n in receipts for n in TEXT), 'Owner correction required'
  latest={}
  for entry in complete_records(LOG):
   if entry.get('package') in TEXT and entry.get('item') and not entry.get('parent_sha256'):
    latest[entry['package']]=entry
  selected=[]
  for name,(short,paras,note) in TEXT.items():
   entry=latest[name]; old=entry['item']
   assert old.get('live_source_checked') and not source_held(old)
   assert sha(old['original_short'],old['original_long'])==old['source_sha256']
   assert candidate_sha(old)==entry['candidate_sha256']
   long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                break_long_words=False,break_on_hyphens=False) for p in paras)
   row=dict(old,candidate_short=short,candidate_long=long)
   validate(row)
   assert not structure_issues(row['original_long'],long) and not issues(row), name
   assert candidate_sha(row)!=candidate_sha(old)
   selected.append((row,dict(manual_note=note,compared_at=time.time())))
  for name in TEXT:
   old=latest[name]['item']
   flag(name,'manual_hold','Superseded source-compared grammar and terminology',
        old['source_sha256'],candidate_sha(old))
  stage(selected)
if __name__=='__main__':main()
