#!/usr/bin/env python3
"""Correct eleven source-compared drafts, then run all local QA tools."""
import hashlib
import json
import subprocess
import sys
import textwrap
import time
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'libknet1t64': '8c52e539a288a9b80abc45d2a5f9afa379a8ea736765f0c5b6e468eb43db62d3', 'libnozzle1t64': 'cab8193325189ed8d95f6dc624623b01a2f938081f2a9d31f39bf7dc702cfd4f', 'transmission-daemon': 'ca61142329954f31d07c984968102c9cea9d802ebb517901d30f8851735cc3d5', 'libreadline-dev': '162e6080494f88bd77267899391d4db527fe98592e152f7dc8583335b8af8405', 'vlc-data': '8211d3bc7fdb54a1cfd02b289475c2d866da85f272452c7f8022fa97cb4a07f4', 'php-symfony-var-exporter': '4481e90cd92bbb9698d6c433c165285765b8d21d302b41a8dcb073d2ee08222f', 'aria2': 'd4a543909a224b15edba52ba1a15ccc6904c51979e7cd7dd0cc84f697b6cf07c', 'gir1.2-gtop-2.0': 'fe373a866b54f497330e9b5226b5556c2d1a17a1b05d2bccd50f84da4b604094', 'libnghttp3-dev': '2560d156d81fa54699a484b6fdd3a8a43bf8dc3384ea14368dae00cef685510c', 'php-symfony-dependency-injection': '5202991f372d9090df6ba346ee36c76e02090e1deefb14012bb3dbd14cd1cddc', 'libsystemd-dev': '9b17ee0f4ddd52e066c0079128f5054c81eb7c99b20732c48934cf7739e234e0'}  # gitleaks:allow - public source SHA256
TEXT = {'libknet1t64': ['Kronosnets kärnbibliotek för nätverksswitchning', ['Kronosnet, ofta kallat knet, är ett nätverksabstraktionslager utformat för system med hög tillgänglighet där redundans, säkerhet, feltolerans och snabb övergång till reservlänkar är centrala krav för programmet.', 'Kronosnet är det nya underliggande nätverksprotokollet för Linux-komponenterna för hög tillgänglighet (Corosync). Det kan använda flera länkar mellan noder, har principer för aktiv/aktiv och aktiv/passiv reservväxling av länkar, automatisk återställning av länkar, FIPS-kompatibel kryptering (nss och/eller openssl), automatisk PMTUd och generellt bättre prestanda än det gamla nätverksprotokollet.', 'Detta paket innehåller bibliotek som används av knet-klienter.']], 'libnozzle1t64': ['bibliotek för hantering av virtuella tap-enheter', ['Detta alltför avancerade hjälpbibliotek hanterar en pool av tap-enheter och tillhandahåller den grundläggande infrastrukturen pre-up.d/up.d/down.d/post-down.d.', 'Detta paket innehåller bibliotek som används av libnozzle-klienter.']], 'transmission-daemon': ['lättviktig BitTorrent-klient (demon)', ['Transmission är en uppsättning lättviktiga BitTorrent-klienter i form av grafiskt gränssnitt, kommandoradsgränssnitt och demon. Alla varianter har ett mycket enkelt och intuitivt gränssnitt ovanpå en effektiv, plattformsoberoende bakända.', 'Detta paket innehåller transmission-daemon.', 'För tillhörande transmission-remote, se paketet transmission-cli eller något av de grafiska gränssnitten transmission-remote-gtk, transgui och tremotesf. Alla dessa kan användas för att styra och övervaka demonen lokalt eller på distans.']], 'libreadline-dev': ['GNU:s readline- och history-bibliotek (utvecklingsfiler)', ['GNU:s readline-bibliotek bidrar till ett enhetligt användargränssnitt för olika program som behöver tillhandahålla ett kommandoradsgränssnitt.', 'GNU:s history-bibliotek tillhandahåller ett enhetligt användargränssnitt för att återkalla tidigare inmatade textrader.', 'Detta paket innehåller utvecklingsfiler.']], 'vlc-data': ['gemensamma data för VLC', ['VLC är VideoLAN-projektets mediespelare. Den spelar upp MPEG, MPEG-2, MPEG-4, DivX, MOV, WMV, QuickTime, WebM, FLAC, MP3, Ogg/Vorbis, DVD, VCD, poddar och multimedieströmmar från olika nätverkskällor.', 'Detta paket innehåller filer för HTTP-gränssnittet och Lua-skript för mediespelaren VLC.']], 'php-symfony-var-exporter': ['exportera serialiserbara PHP-datastrukturer till vanlig PHP-kod', ['Symfony VarExporter gör det möjligt att exportera alla serialiserbara PHP-datastrukturer till vanlig PHP-kod.', 'Symfony är ett PHP-ramverk, en uppsättning verktyg och en utvecklingsmetodik.']], 'aria2': ['snabbt hämtningsverktyg för kommandoraden', ['Aria2 är en hämtningsklient för kommandoraden som stöder återupptagning och segmenterad hämtning. Protokoll som stöds är HTTP/HTTPS/SFTP/FTP/BitTorrent och det har även stöd för Metalink.']], 'gir1.2-gtop-2.0': ['gtop-bibliotek för systemövervakning (gir-bindningar)', ['Biblioteket gtop läser information om processer och systemets tillstånd. Det används av GNOME-skrivbordsmiljön.', 'Detta paket kan användas av andra paket som använder GIRepository-formatet för att generera dynamiska bindningar.']], 'libnghttp3-dev': ['HTTP/3-mappning över QUIC och QPACK (utvecklingsfiler)', ['nghttp3 är en implementation av HTTP/3-mappning över QUIC (RFC 9114) och QPACK (RFC 9204). Biblioteket är skrivet i C.', 'Detta paket innehåller utvecklingsfilerna.']], 'php-symfony-dependency-injection': ['standardisera och centralisera konstruktion av objekt', ['Symfony DependencyInjection Component gör det möjligt att standardisera och centralisera hur objekt konstrueras i ett program.', 'Symfony är ett PHP-ramverk, en uppsättning verktyg och en utvecklingsmetodik.']], 'libsystemd-dev': ['systemd-hjälpbibliotek – utvecklingsfiler', ['Detta bibliotek tillhandahåller API:er för att kommunicera med olika systemkomponenter, såsom systemjournalen, systemets tjänstehanterare, D-Bus med flera.', 'Detta paket innehåller de filer som behövs för att utveckla program som använder libsystemd.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
  revised = dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release))
 if not selected:
  return
 rows=[r[3] for r in selected]
 token=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    print(name,'QA rejected',flush=True)
    continue
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
