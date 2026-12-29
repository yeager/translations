#!/usr/bin/env python3
"""Prepare a corrected Swedish draft from the source-matched Ubuntu translation."""
import json
from pathlib import Path
from ddtp_promote_workbench import wrap
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate

ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'DDTP-review-workbench-ubuntu-live-008.json'
OUT=ROOT/'DDTP-encode-locale-proposal-001.json'
def main():
 row=next(r for r in json.loads(SOURCE.read_text()) if r['package']=='libencode-locale-perl')
 if (not row.get('ubuntu_sources') or not row.get('live_source_checked')
     or row['source_sha256']!='6fac3962f55126f524b4739052fe8fff20e2498d42a466f0b886240b72f7f8b7'
     or sha(row['original_short'],row['original_long'])!=row['source_sha256']):
  raise ValueError('Source evidence changed')
 paras=[
  'I många tillämpningar är det klokt att låta Perl använda Unicode för de strängar som det bearbetar. De flesta av Perls gränssnitt mot omvärlden är fortfarande bytebaserade. Programmen måste därför avkoda bytesträngar som kommer in från omvärlden och koda dem igen när de lämnar programmet.',
  'POSIX-systemet för lokalinställningar används för att ange både de språkkonventioner som användaren efterfrågar och den önskade teckenuppsättning som ska användas vid in- och utmatning. Modulen Encode::Locale söker upp teckenuppsättningen och kodningen (kallad CODESET i lokalterminologin) och ser till att modulen Encode känner till denna kodning under namnet "locale". Det innebär att byte från miljön kan konverteras till Unicode-strängar genom anropet Encode::encode(locale => $bytes) och konverteras tillbaka med Encode::decode(locale => $string).'
 ]
 item={k:row[k] for k in ('package','popcon_rank','description_id','description_md5',
                          'original_short','original_long','source_sha256','ubuntu_sources')}
 item.update(candidate_short='verktyg för att bestämma kodningen för lokalinställningen',
             candidate_long='\n .\n'.join(map(wrap,paras)),live_source_checked=True,
             advisory_only=True,language_checked=False,second_pass_checked=False,draft_variant='ubuntu')
 validate(dict(item,language_checked=True))
 with OUT.open('x') as out:json.dump([item],out,ensure_ascii=False,indent=2);out.write('\n')
 print(OUT.name)
if __name__=='__main__':main()
