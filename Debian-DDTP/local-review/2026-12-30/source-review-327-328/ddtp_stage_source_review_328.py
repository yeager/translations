#!/usr/bin/env python3
"""Stage manually aligned list descriptions."""
from ddtp_workbench_semantic_stage import ROOT
import json,re,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_send_parallel import validate
from ddtp_surface_language import issues
raw={r['package']:r for r in json.load(open(ROOT/'DDTP-source-review-327.json'))}
wrap=lambda p:textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def make(name,short,paras):
 r=raw[name]
 row={k:r[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
 row.update(candidate_short=short,candidate_long='\n .\n'.join(paras),language_checked=True,live_source_checked=True,second_pass_checked=False)
 validate(row)
 print(name,'structure',s.structure_issues(r['original_long'],row['candidate_long']),'triage',s.triage(row)['issues'],'surface',issues(row))
 return row
rows=[]
rows.append(make('ruby-fog-xml','XML-tolkning för fog-leverantörer',[
 wrap("Utdrag av de XML-tolkningsverktyg som delas mellan ett antal leverantörer i gemen 'fog'. fog är Ruby-biblioteket för molntjänster, från topp till tå."),
 '  * '+wrap('Collections tillhandahåller ett förenklat gränssnitt som gör det lättare att arbeta med och växla mellan moln.').lstrip(),
 '  * '+wrap('Requests gör det möjligt för avancerade användare att få ut mesta möjliga av funktionerna i varje enskilt moln.').lstrip(),
 '  * Mocks gör testning och integrering till en barnlek.'
]))
sections=[
('Huvudprogram:',[
 ('scan','Sök efter kanaler på din digitala tv-enhet'),
 ('dvbscan','Ett annat verktyg för frekvenssökning'),
 ('czap, szap, tzap','Inställningsverktyg för DVB-C, DVB-S, DVB-T'),
 ('azap','Inställningsverktyg för ATSC'),
 ('gnutv','Ställ in, titta på och strömma tv')]),
('Allmänna verktyg:',[
 ('dvbdate','Ställ in klockan från digital-tv'),
 ('dvbnet','Styr digitala datanätverksgränssnitt'),
 ('dvbtraffic','Övervaka trafik på en digital enhet'),
 ('femon','Övervaka inställningen på en digital tv-enhet'),
 ('zap','Ställer bara in en digital enhet'),
 ('atsc_epg','Visa ATSC:s elektroniska programguide (kommande program)'),
 ('alevt','Texttv-läsare')]),
('Maskinvaruspecifika verktyg:',[
 ('util/av7110_loadkeys','Ladda fjärrkontrollens knappar till ett av7110-baserat kort'),
 ('util/dib3000-watch','Övervaka DIB3000-demodulatorer'),
 ('util/dst-utils','Verktyg för DST-baserade kort'),
 ('util/ttusb_dec_reset','Återställ en TechnoTrends TTUSB DEC-enhet')]),
('Bibliotek:',[
 ('lib/libdvbapi','Gränssnittsbibliotek för digitala tv-enheter'),
 ('lib/libdvbcfg','Bibliotek för att tolka/skapa digitala tv-kanaler'),
 ('lib/libdvbsec','Bibliotek för åtgärder inom styrning av satellitutrustning'),
 ('lib/libucsi','Snabbt bibliotek för tolkning av SI-tabeller i MPEG2 Transport Stream'),
 ('lib/libdvben50221','Implementation av en Cenelec EN 50221 CAM-stack'),
 ('lib/libdvbmisc','Övriga verktyg som används av de andra biblioteken')])]
source=raw['dvb-apps']['original_long']
for _,items in sections:
 for name,_ in items: assert name in source,name
paras=[wrap('Program och verktyg för inledande konfiguration, testning och drift av en DVB-enhet som stöder standarderna DVB-S, DVB-C, DVB-T och ATSC.')]
for heading,items in sections:
 paras.append(' '+heading+'\n'+'\n'.join(textwrap.fill('. '+name+' - '+desc,79,initial_indent='  ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False) for name,desc in items))
rows.append(make('dvb-apps','Program för digital videoutsändning (DVB)',paras))

import fcntl,hashlib,time
HASH='a60c2ebe613a11b081e2f255cf4e8416c809c1f256113f837e66b8e8823bfc86'
from ddtp_workbench_semantic_stage import stage,append
from ddtp_queue_correct_worker import candidate_sha
assert hashlib.sha256((ROOT/'DDTP-source-review-327.json').read_bytes()).hexdigest()==HASH
jobs=[]
for row in rows:
 assert not s.structure_issues(row['original_long'],row['candidate_long'])
 assert not s.triage(row)['issues'] and not issues(row)
 jobs.append((row,dict(package=row['package'],source_sha256=row['source_sha256'],
  candidate_sha256=candidate_sha(row),item=row,status='compared',
  protocol='local-assistant-source-v1',manual_note='Compared each list item and preserved identifiers and ordering.',
  compared_at=time.time(),timestamp=time.time())))
with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 existing=json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())
 assert not {r['package'] for r in rows}.intersection(x['package'] for x in existing)
 stage(jobs)
 for _,entry in jobs:append(entry)
