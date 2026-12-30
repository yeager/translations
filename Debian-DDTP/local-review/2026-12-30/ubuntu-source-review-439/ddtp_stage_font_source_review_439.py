#!/usr/bin/env python3
"""Compare the font description, retaining exact locale and font names."""
import fcntl,json,time,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

def wrap(p):return textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  raw=json.loads((s.ROOT/'DDTP-ubuntu-source-review-439.json').read_text())[0]
  name=raw['package']
  if name in {r['package'] for r in json.loads(s.EVIDENCE.read_text())}:return
  paras=[
   'WenQuanYi Zen Hei är ett kinesiskt teckensnitt i Hei-Ti-stil (utan seriffer). Det är avsett för allmän textformatering och visning på skärm av kinesiska tecken och många andra språk. De kraftigare strecken i teckensnittets glyfer förbättrar skärmkontrasten och gör texten lättare att läsa och känna igen. De inbäddade bitmappsglyferna förbättrar visningen på skärmen ytterligare och kan aktiveras med de medföljande konfigurationsfilerna.',
   'WenQuanYi Zen Hei täcker nästan alla kinesiska Hanzi-glyfer, både förenklade och traditionella former. Teckensnittet innehåller över 35 000 glyfer, däribland över 21 000 kinesiska Hanzi. Det täcker hela teckenuppsättningen GBK (CP936), CJK Unified Ideographs samt de kodpunkter som behövs för språkområdena zh_CN, zh_SG, zh_TW, zh_HK, zh_MO, ja (japanska) och ko (koreanska) i fontconfig.',
   'Från version 0.8 tillhandahåller det här teckensnittspaketet två familjer, det proportionella ”WenQuanYi Zen Hei” och det fastbreddade ”WenQuanYi Zen Hei Mono”.']
  row={k:raw[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
  row.update(candidate_short='”WenQuanYi Zen Hei” – kinesiskt teckensnitt i Hei-Ti-stil (utan seriffer)',
   candidate_long='\n .\n'.join(map(wrap,paras)),language_checked=True,live_source_checked=True,second_pass_checked=False)
  validate(row)
  assert not structure_issues(row['original_long'],row['candidate_long'])
  assert not triage(row)['issues'],triage(row)['issues']
  row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
  entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
   item=row,status='compared',protocol='local-assistant-source-v1',
   manual_note='Compared source font coverage, numeric counts, locale codes and family names.',
   compared_at=time.time(),timestamp=time.time())
  s.stage([(row,entry)]);s.append(entry)
if __name__=='__main__':main()
