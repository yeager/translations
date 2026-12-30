import json,hashlib,time,fcntl
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
r=json.loads(Path('DDTP-source-review-379.json').read_text())[0]
assert r['source_sha256']=='b2b7628e60fe12107b257a060e186efff56694ecf29f417d80b0e8281e6a25d4'
long=""" Subtitle Editor är ett GTK+3-verktyg för att redigera undertexter. Det kan
 användas för nya undertexter eller för att omvandla, redigera, korrigera och
 förfina befintliga undertexter.
 .
 Programmet visar också ljudvågor, vilket gör det lättare att synkronisera
 undertexter med röster.
 .
 Detta paket har följande funktioner
 .
  o Gränssnitt för flera dokument.
  o Stöd för internationalisering.
  o Videospelare integrerad i huvudfönstret (baserad på GStreamer).
  o Kan spela upp en förhandsvisning i en extern videospelare (MPlayer eller
    någon annan).
  o Stilredigerare.
  o Flytta undertext.
  o Skala.
  o Dela och sammanfoga undertexter.
  o Redigera text och justera tider (start, slut).
  o Generera vågform från video.
 .
 Format som stöds:
 .
  o Sub Station Alpha.
  o Advanced Sub Station Alpha.
  o SubRip.
  o MicroDVD.
  o MPL2.
  o MPsub (MPlayer-undertext).
  o SubViewer 2.0.
  o Oformaterad text.
  o Adobe Encore DVD."""
row={k:r[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
row.update(candidate_short='Grafisk undertextredigerare med ljudvågsvisning',candidate_long=long,language_checked=True,live_source_checked=True,second_pass_checked=False)
s.validate(row)
print('triage',s.triage(row)['issues'],'structure',s.structure_issues(row['original_long'],long),'surface',__import__('ddtp_surface_language').issues(row),flush=True)

with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
 fcntl.flock(lock,fcntl.LOCK_EX)
 path=Path('DDTP-source-holds.json'); holds=json.loads(path.read_text())
 hold=holds.get('subtitleeditor')
 if hold:
  assert hold['source_sha256']==row['source_sha256']
  Path('DDTP-source-hold-resolution-379.json').write_text(json.dumps(hold,indent=2)+'\n')
  del holds['subtitleeditor']
  s.write_json(path,holds)
 entry=dict(package=row['package'],source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),item=row,status='compared',protocol='local-assistant-source-v1',manual_note='Compared all feature and format entries with source, retaining list layout.',compared_at=time.time(),timestamp=time.time())
 s.stage([(row,entry)]);s.append(entry)
