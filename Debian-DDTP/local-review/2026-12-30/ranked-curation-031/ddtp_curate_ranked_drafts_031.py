#!/usr/bin/env python3
"""Compare ranked drafts with the complete English descriptions."""
import json,re,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
T={'qmmp':('Funktionsrik ljudspelare med stöd för många format',[
'Qmmp är en funktionsrik ljudspelare med stöd för många format. Den är skriven i Qt.',
'Format som stöds:\n  - MPEG1 lager 2/3\n  - Ogg Vorbis\n  - Ogg Opus\n  - Inbyggt FLAC, Ogg FLAC\n  - Musepack\n  - WavePack\n  - Trackermoduler (mod, s3m, it, xm osv.)\n  - ADTS AAC\n  - CD Audio\n  - WMA, Monkey’s Audio (och andra format som FFmpeg-biblioteket tillhandahåller)\n  - PCM WAVE (och andra format som libsndfile-biblioteket tillhandahåller)\n  - MIDI\n  - SID\n  - Chiptune-format (AY, GBS, GYM, HES, KSS, NSF, NSFE, SAP, SPC, VGM, VGZ, VTX)',
'DSP-effekter:\n  - BS2B-effekt\n  - samplingsfrekvensomvandlare\n  - LADSPA-effekter\n  - extra stereo\n  - övertoning',
'Visuella effekter:\n  - projectM-visualisering\n  - spektrumanalysator',
'Ljudutmatning via:\n  - ALSA\n  - OSS\n  - PulseAudio\n  - PipeWire\n  - JACK\n  - QtMultimedia\n  - Icecast',
'Andra funktioner:\n  - stöd för skal till XMMS och Winamp 2.x\n  - alternativt användargränssnitt baserat på standardwidgetar\n  - 10-bands equalizer\n  - stöd för strömmar i MP3, Vorbis, AAC och AAC+\n  - MPRIS\n  - identifiering av flyttbara enheter (via UDisks)\n  - låttexter\n  - stöd för omslagsbilder\n  - stöd för CUE-filer\n  - stöd för inbäddade CUE-data (för FLAC, WavPack och Monkey’s Audio)\n  - flera spellistor\n  - automatisk identifiering av teckenuppsättningar för cue-filer och ShoutCast-metadata\n  - spellisteformat: m3u, pls, xspf\n  - stöd för ReplayGain\n  - sändning av lyssningshistorik till Last.fm, Libre.fm och ListenBrainz\n  - CDDB-stöd\n  - strömläsare\n  - konverterare för ljudformat\n  - körning av externa program vid spårbyte\n  - ReplayGain-skanner\n  - arkivläsare (RAR och 7z)\n  - ljudinspelning\n  - lyssningshistorik\n  - mediebibliotek'])}
def formatted(parts):
 out=[]
 for p in parts:
  lines=[]
  for line in p.splitlines():
   m=re.match(r'  ([*+-]) (.*)',line)
   if m:
    lines.append(textwrap.fill(m[2],77,initial_indent='  '+m[1]+' ',subsequent_indent='    ',break_on_hyphens=False))
   else:lines.append(textwrap.fill(line,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False))
  out.append('\n'.join(lines))
 return '\n .\n'.join(out)
rows=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-027.json').read_text()):
 n=r['package']
 if n not in T:continue
 short,paras=T[n];long=formatted(paras)
 row={k:r[k] for k in ('package','popcon_rank','description_md5','description_id','original_short','original_long','source_sha256')}
 row.update(candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
  live_source_checked=True,review_stage='yeager_local',advisory_only=True,
  review_note='Compared source paragraphs, lists, technical names and package functions; corrected Swedish wording.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 rows.append(row)
write_json(root/'DDTP-ranked-curated-031.json',rows)
print('Curated',len(rows))
