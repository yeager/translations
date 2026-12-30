#!/usr/bin/env python3
"""Stage two source-compared descriptions while preserving list paragraphs."""
import fcntl,json,time,textwrap
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

texts={
'lsp-plugins-vst':('LSP (Linux Studio Plugins) – ljudinsticksmoduler (VST-insticksmoduler)',[
'LSP (Linux Studio Plugins) tillhandahåller en samling ljudeffekter, synthesizers och ett urval ljudverktyg för musik- och ljudproduktion. Det tillhandahåller fristående JACK-klienter och integreras i ramverken för insticksmoduler LV2, CLAP, LADSPA, VST3 och VST2.',
'LSP tillhandahåller följande insticksmoduler:',
'Ljudeffekter: begränsare, dynamikprocessorer, expandrar, grindar, grafiska equalizers, impulssvar, impulshall, kompressorer, flerbandskompressorer, parametriska equalizers, fasdetektorer, sidokedjestyrda flerbandskompressorer, sidokedjebegränsare, sidokedjedynamikprocessorer, sidokedjeexpandrar, sidokedjegrindar, sidokedjekompressorer, slapback-fördröjningar, fördröjningskompensatorer och utlösare.',
'Synthar: samplare och multisamplare.',
'Verktyg: latensmätare, oscillatorer, profilerare, spektrumanalysatorer och MIDI-utlösare.',
'Detta paket innehåller VST2-insticksmodulerna.']),
'scsitools':('Samling verktyg för hantering av SCSI-maskinvara',[
'Detta paket är en samling verktyg för att hantera SCSI-maskinvara:',
' scsiinfo: visar lågnivåinformation om SCSI-enheter och ändrar deras inställningar,\n scsi-spin: ett program för att manuellt starta och stoppa rotationen hos en SCSI-enhet.',
'Observera att dessa verktyg kräver viss kunskap för att användas korrekt eftersom de kan skada systemet.'])
}
def main():
 rows=json.loads(Path('DDTP-source-review-395.json').read_text())
 jobs=[]
 for r in rows:
  name=r['package'];short,paras=texts[name]
  assert s.sha(r['original_short'],r['original_long'])==r['source_sha256']
  parts=[]
  for p in paras:
   if '\n' in p:
    parts.append('\n'.join(textwrap.fill(line.strip(),79,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False) for line in p.splitlines()))
   else:
    parts.append(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False))
  row={k:r[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
  row.update(candidate_short=short,candidate_long='\n .\n'.join(parts),language_checked=True,live_source_checked=True,second_pass_checked=False)
  s.validate(row)
  issues=s.triage(row)['issues']
  assert not issues,(name,issues)
  assert not s.structure_issues(r['original_long'],row['candidate_long'])
  entry=dict(package=name,source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(row),item=row,status='compared',
             protocol='local-assistant-source-v1',manual_note='Compared all listed features, formats and tool descriptions with source.',
             compared_at=time.time(),timestamp=time.time())
  jobs.append((row,entry))
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  s.stage(jobs)
  for _,entry in jobs:s.append(entry)
if __name__=='__main__':main()
