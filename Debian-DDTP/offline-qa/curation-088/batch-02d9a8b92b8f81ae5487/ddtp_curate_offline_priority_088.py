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
EXPECTED_SOURCE = {'libkirigamicontrols6': '071c5ab5b4f304820f883764e88658cfa7e18a8fea2026249c89c9e9d2c7a3aa', 'libkirigamiforms6': 'f36412abcdd9fdc4c78b76d86a97ac941e025ee91f40331f32627aea84477b50', 'libhdf5-hl-320': '65c3f83fcde77db9acad9e997b6f5ce1b057c319fd85635053aebb11e6b31e4e', 'libswt-cairo-gtk-4-jni': 'b6f1a8a402614d5c804c5d28e71ef510814b3cac3c3b6c050528cddb77bdf99a', 'php8.6-sqlite3': 'b07f19af3edf0d972292f61696ea05182e5807ccbd2ba232ce65c335d25cdc5e', 'php8.6-gmp': '591b362f9a767599cf08008fcee5aaa821ee978bbd2832720a4b8cb149045ad4', 'php8.6-soap': 'b52f8605bc70c2757d123d64ec49eda49964185a1c351289500a7a953ac9b4b6', 'libstk-5.0.0': 'f55b24283adda522033938aafb56495198bd68e38e4490b798a2a3b8ca1f6f3b', 'php8.6-redis': '46505441a0ce1afd253283d6b59ca6e11fcac1ef04098233ccd79964910ee056', 'libarrow2600': '4477b81e213ffebebf5be30e02c6e1aee5f80d152c639d7e5df108e793458aec', 'libparquet2600': '677436020c37a4def5cf0fea014863e6d268f905f12cbc22f89bcc945276ee1f', 'libopencv-superres410': '6dd0dbff407a3ad9286162cab7f81a426608fc81697f1caab88c4711b7b20a71', 'libopencv-videostab410': 'b0a1616dfbc07a877014b05345be51bdc25684c4efd755a93d9e2a7eaeff1ec0', 'kcolorchooser': '3851b28dc3ccf965fa23cae6bd80ef0c0c313850c2630a037dacb0f11eeceb7e', 'python3-txaio': '714b425427d9d04a4484e2cee883a7ef3bc2222a5aa426e9507ea52bf927a3ee'}  # gitleaks:allow - public source SHA256
TEXT = {'libkirigamicontrols6': ('QtQuick-komponenter för mobilt bruk – kontroller', ['Kirigami är en uppsättning QtQuick-komponenter som för närvarande riktar sig till mobila enheter, både Plasma Mobile och Android, och framöver även till skrivbordet. Det är en uppsättning högnivåkomponenter som gör det möjligt att skapa program som ser bra ut och känns naturliga på både mobila enheter och skrivbord samt följer Kirigamis riktlinjer för användargränssnitt. Komponenterna riktar sig till alla som vill använda QtQuick som huvudsakligt gränssnitt i ett program, särskilt för mobila plattformar, utan att lägga till många beroenden. De fungerar på flera plattformar, bland annat Plasma Mobile, Linux på skrivbordet, Android och Windows.', 'Detta paket innehåller Kirigamis kontrollbibliotek.']), 'libkirigamiforms6': ('QtQuick-komponenter för mobilt bruk – formulär', ['Kirigami är en uppsättning QtQuick-komponenter som för närvarande riktar sig till mobila enheter, både Plasma Mobile och Android, och framöver även till skrivbordet. Det är en uppsättning högnivåkomponenter som gör det möjligt att skapa program som ser bra ut och känns naturliga på både mobila enheter och skrivbord samt följer Kirigamis riktlinjer för användargränssnitt. Komponenterna riktar sig till alla som vill använda QtQuick som huvudsakligt gränssnitt i ett program, särskilt för mobila plattformar, utan att lägga till många beroenden. De fungerar på flera plattformar, bland annat Plasma Mobile, Linux på skrivbordet, Android och Windows.', 'Detta paket innehåller Kirigamis formulärbibliotek.']), 'libhdf5-hl-320': ('HDF5-körfiler på hög nivå – seriell version', ['Hierarchical Data Format 5 (HDF5) är ett filformat och bibliotek för lagring av vetenskapliga data. HDF5 utformades och implementerades för att avhjälpa bristerna i HDF4.x. Det har en kraftfullare och flexiblare datamodell, stöder filer större än 2 GB och stöder parallell in- och utmatning.', 'Detta paket innehåller körfilerna för C-API:et på hög nivå för seriella plattformar.']), 'libswt-cairo-gtk-4-jni': ('Cairo JNI-bibliotek för Standard Widget Toolkit för GTK+', ['Standard Widget Toolkit (SWT) är en snabb och funktionsrik verktygslåda för grafiska Java-gränssnitt. För plattformar med befintliga SWT-implementationer ger den effektiv, portabel och snabb åtkomst till plattformens egna kontroller och användargränssnittsfunktioner.', 'Detta paket innehåller JNI-biblioteken för Cairo.']), 'php8.6-sqlite3': ('SQLite3-modul för PHP', ['Detta paket tillhandahåller SQLite3-modulerna för PHP.', 'PHP (en rekursiv akronym för PHP: Hypertext Preprocessor) är ett välanvänt skriptspråk med öppen källkod för allmänna ändamål. Det lämpar sig särskilt för webbutveckling och kan bäddas in i HTML.']), 'php8.6-gmp': ('GMP-modul för PHP', ['Detta paket tillhandahåller GMP-modulerna för PHP.', 'PHP (en rekursiv akronym för PHP: Hypertext Preprocessor) är ett välanvänt skriptspråk med öppen källkod för allmänna ändamål. Det lämpar sig särskilt för webbutveckling och kan bäddas in i HTML.']), 'php8.6-soap': ('SOAP-modul för PHP', ['Detta paket tillhandahåller SOAP-modulerna för PHP.', 'PHP (en rekursiv akronym för PHP: Hypertext Preprocessor) är ett välanvänt skriptspråk med öppen källkod för allmänna ändamål. Det lämpar sig särskilt för webbutveckling och kan bäddas in i HTML.']), 'libstk-5.0.0': ('verktygslåda för ljudsyntes', ['Sound Synthesis Toolkit är ett C++-bibliotek med implementationer av flera ljudsyntesalgoritmer, från frekvensmodulering till fysikalisk modellering och andra metoder. Det kan användas som bibliotek men tillhandahåller också flera användbara programsynthar.']), 'php8.6-redis': ('PHP-tillägg för kommunikation med Redis', ['Detta tillägg låter PHP-program kommunicera med Redis, en beständig nyckelvärdeslagring. Modulen php-redis tillhandahåller ett enkelt objektorienterat gränssnitt.']), 'libarrow2600': ('Apache Arrow-bibliotek för databearbetning', ['Apache Arrow definierar ett språköberoende kolumnbaserat minnesformat för plana och nästlade data, organiserat för effektiva analysoperationer på modern maskinvara som processorer och grafikprocessorer. Arrows minnesformat stöder också läsning utan kopiering för blixtsnabb dataåtkomst utan serialiseringskostnad.', 'Arrows bibliotek implementerar formatet och tillhandahåller byggstenar för en rad användningsfall, inklusive analys med höga prestanda. Många populära projekt använder Arrow för att leverera kolumnbaserade data effektivt eller som grund för analysmotorer.', 'Detta paket tillhandahåller C++-biblioteksfiler.']), 'libparquet2600': ('Apache Parquet är ett kolumnbaserat lagringsformat', ['Apache Arrow definierar ett språköberoende kolumnbaserat minnesformat för plana och nästlade data, organiserat för effektiva analysoperationer på modern maskinvara som processorer och grafikprocessorer. Arrows minnesformat stöder också läsning utan kopiering för blixtsnabb dataåtkomst utan serialiseringskostnad.', 'Arrows bibliotek implementerar formatet och tillhandahåller byggstenar för en rad användningsfall, inklusive analys med höga prestanda. Många populära projekt använder Arrow för att leverera kolumnbaserade data effektivt eller som grund för analysmotorer.', 'Detta paket tillhandahåller C++-biblioteksfiler för bearbetning av Apache Parquet-formatet.']), 'libopencv-superres410': ('bibliotek för superupplösning inom datorseende', ['Detta paket innehåller körbiblioteken för superupplösning i OpenCV (Open Computer Vision).', 'Open Computer Vision Library är en samling algoritmer och exempelkod för olika datorseendeproblem. Biblioteket är kompatibelt med IPL (Intel’s Image Processing Library) och kan vid tillgång använda IPP (Intel’s Integrated Performance Primitives) för bättre prestanda.', 'OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt funktioner på hög nivå för videoinhämtning, bildbehandling och analys, strukturanalys, rörelseanalys och objektspårning, objektigenkänning, kamerakalibrering och tredimensionell rekonstruktion.']), 'libopencv-videostab410': ('bibliotek för videostabilisering inom datorseende', ['Detta paket innehåller körbiblioteken för videostabilisering i OpenCV (Open Computer Vision).', 'Open Computer Vision Library är en samling algoritmer och exempelkod för olika datorseendeproblem. Biblioteket är kompatibelt med IPL (Intel’s Image Processing Library) och kan vid tillgång använda IPP (Intel’s Integrated Performance Primitives) för bättre prestanda.', 'OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt funktioner på hög nivå för videoinhämtning, bildbehandling och analys, strukturanalys, rörelseanalys och objektspårning, objektigenkänning, kamerakalibrering och tredimensionell rekonstruktion.']), 'kcolorchooser': ('färgväljare och palettredigerare', ['KColorChooser är ett färgpalettverktyg för att blanda färger och skapa egna färgpaletter. Med pipetten kan det hämta färgen från valfri bildpunkt på skärmen.', 'Ett antal vanliga färgpaletter ingår, till exempel standardfärgerna för webben och Oxygen-färgschemat.', 'Detta paket ingår i KDE:s grafikmodul.']), 'python3-txaio': ('kompatibilitets-API mellan asyncio, Twisted och Trollius – Python 3.x', ['Txaio är ett hjälpbibliotek för att skriva kod som körs oförändrad på både Twisted och asyncio.', 'Det liknar six men kapslar in skillnaderna mellan Twisted och asyncio så att man kan skriva kod som körs oförändrad på båda, så kallad källkodskompatibilitet. Användaren kan alltså välja om Twisted eller asyncio ska vara ett beroende.', 'Detta paket innehåller modulen för Python 3.x.'])}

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
