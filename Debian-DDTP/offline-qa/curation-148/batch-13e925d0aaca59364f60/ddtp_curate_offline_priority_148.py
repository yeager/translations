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
EXPECTED_SOURCE = {'libparlatype7': '34f9952323974b56d7bea2ca75bc27a23d4823b1883da38aff10289dc5d09061', 'libspreadsheet-read-perl': '6fe7742302e8e8adb0d80cecdfd736f421186942d057c9946a3f14799a2a83f2', 'loudgain': 'd062e1a0fbe6323cc9535afbfb7add464aebe2f979dbd1eb4f9bebc1db51fe4b', 'mandoc': '5b2e116b0d3204393b2c6f495466e26e262a09192cc1087ee96a244a44ef2061', 'mkdocs-material-extensions': 'cace69f777c31340d245e7e45a45e2c5060d784ea59681898c88799ef57702c2', 'python3-alsaaudio': 'd34f9af9ab08bd5fc154cc2be6001be060314ac70b2c384b232bb5470af452f7', 'qmltermwidget-common': 'b43da7220f865cde1dcd1af0e3b2608fc621501b31726e48b7db7c19abc74b29', 'sng': '41ce17ab5c0f15711a7e7eccf4bcb9a7653d07cc3a8ed660908cf0e38bcb9916', 'tea-data': '40986e6be4cea3e0ee5bd04e56a1fab7338a32dfbeb1fa42cf39b4eb7318b668', 'toil': '530be9dcb1c06144de8822e3fb940c350af9ddce9313898e2e994ed7ef2c6f9c', 'wesperanto': '5596c83a191902d935895d25a0604c4f540f2642d468f5e02ceefd92339eb7ce', 'x11-touchscreen-calibrator': '28bf881403110b0aed9e732e27806cc58612c149c96a13ebcf1604c2dcf9b952', 'asclock-themes': 'e19ec39c031c2e7322c40141d5127291da29426a8ec83334a2fbcfa989d6f230', 'aspell-pa': '001d04e9d9d68ec09f0c868b3f5aa758aa68f5bba517b345b9de68d7dffdd95a'}  # gitleaks:allow - public source SHA256
TEXT = {'libparlatype7': ['Bibliotek för Parlatype – körningsversion', ['Tillhandahåller GStreamer-bakänden för Parlatype, en vågformsläsare och en widget för visning av vågformer. Den används främst av Parlatype men är även öppen för andra program.', 'Detta paket innehåller körningsbibliotek som behövs av Parlatype.']], 'libspreadsheet-read-perl': ['Läsare för vanliga kalkylbladsformat', ['Spreadsheet::Read är en Perl-modul som försöker läsa valfritt kalkylblad transparent och returnera innehållet på ett enhetligt sätt, oberoende av vilken tolkningsmodul som faktiskt läser kalkylbladet.', 'För OpenOffice- och LibreOffice-filer använder modulen Spreadsheet::ParseODS eller Spreadsheet::ReadSXC (båda i libspreadsheet-readsxc-perl).', 'För Microsoft Excel använder modulen Spreadsheet::ParseExcel (libspreadsheet-parseexcel-perl) eller Spreadsheet::ParseXLSX (libspreadsheet-parsexlsx-perl) / Excel::ValueReader::XLSX (libexcel-valuereader-xlsx-perl).', 'För kommaseparerade filer (CSV) använder modulen Text::CSV_XS (libtext-csv-xs-perl) eller Text::CSV_PP (libtext-csv-perl).', 'För SquirrelCalc finns en mycket enkel inbyggd tolk.']], 'loudgain': ['Ljudstyrkenormalisering enligt ReplayGain 2.0 och EBU R128', ['loudgain är ett program för ljudstyrkenormalisering som läser igenom musikfiler och beräknar normaliserad förstärkning och toppvärden för ljudstyrkan enligt standarden EBU R128/ITU BS.1770 (-18 LUFS).', 'På begäran kan loudgain lägga in metadata som är kompatibla med ReplayGain 2.0 i en fil, men det ändrar aldrig själva ljuddata.', 'loudgain stöder ljudformaten FLAC, Ogg, MP2, MP3, MP4, M4A, ALAC, Opus, ASF, WMA, WAV, WavPack, AIFF och APE. Videofiler med kompatibla ljudströmmar stöds också.']], 'mandoc': ['Verktyg för att kompilera BSD-manualsidor', ['mandoc är en samling verktyg som kompilerar mdoc, makrospråket i roff som föredras för BSD-manualsidor, och man, det historiskt vanligaste språket för UNIX-manualer. Det är litet, skrivet i ISO C, licensierat under ISC och ganska snabbt. Huvudkomponenten är verktygsprogrammet mandoc, som bygger på den validerande kompilatorn libmandoc och formaterar utdata för UNIX-terminaler (med stöd för språk- och regioninställningar med breda tecken), XHTML, HTML, PostScript och PDF.']], 'mkdocs-material-extensions': ['Markdown-tillägg för MkDocs Material', ['Detta paket är en samling tillägg för Python Markdown.', 'MkDocs Material tillhandahåller många ikoner från Material, Font Awesome och Octicons genom att infoga SVG-ikoner direkt i källan. Det finns för närvarande inget enkelt sätt att komma åt dessa ikoner och infoga dem fritt i Markdown-innehåll. Användarna måste själva inkludera ikonfonterna och göra det med HTML.', 'Denna modul låter dig använda Emoji-tillägget i PyMdown Extensions för att enkelt infoga MkDocs Materials SVG-resurser med syntaxen :emoji:. Detta görs genom att skapa ett eget emojiindex och en emojigenerator. Det anpassade indexet tillhandahåller en modifierad version av Emoji-tilläggets Twemoji-index.']], 'python3-alsaaudio': ['ALSA-bindningar för Python 3', ['Detta paket innehåller omslag för åtkomst till ALSA-API:t från Python. Åtkomst till PCM-enheter och mixern stöds. Åtkomst till MIDI-sekvenserare stöds ännu inte.', 'Detta paket tillhandahåller modulen alsaaudio för Python 3.']], 'qmltermwidget-common': ['Arkitekturoberoende filer för QML-modulen Terminal Widget', ['Detta projekt är en portning av qtermwidget till QML. Det är skrivet för att ligga så nära uppströmsprojektet som möjligt för att möjliggöra samarbete.', 'För närvarande används insticksmodulen av cool-retro-term och lomiri-terminal-app.', 'Detta paket innehåller arkitekturoberoende filer för QML-modulen Terminal Widget, såsom färgscheman.']], 'sng': ['Specialiserat märkspråk för att representera PNG-innehåll', ['SNG (Scriptable Network Graphics) är ett litet språk särskilt utformat för att representera hela innehållet i en PNG-fil (Portable Network Graphics) i redigerbar form. Därmed kan SNG som representerar avancerad grafik och data i kompletterande block enkelt skapas eller ändras med enbart textverktyg.', 'SNG implementeras av en kompilator/dekompilator som heter sng och som översätter förlustfritt mellan SNG och PNG.']], 'tea-data': ['Grafisk textredigerare med syntaxfärgning – datafiler', ['TEA ger dig hundratals funktioner. En kopp te kanske?', 'Detta paket innehåller statiska data som behövs för paketet tea.']], 'toil': ['Plattformsoberoende arbetsflödesmotor', ['Toil är en skalbar, effektiv, plattformsoberoende och lättanvänd arbetsflödesmotor helt i Python. Den fungerar med flera etablerade lastbalanserare som Slurm och Sun Grid Engine. Toil är också kompatibel med Common Workflow Language (CWL) via gränssnittet ”toil-cwl-runner”, som detta paket gör tillgängligt via Debians alternativsystem under aliaset ”cwl-runner”.']], 'wesperanto': ['Esperantoordlista för /usr/share/dict', ['Detta paket tillhandahåller filen /usr/share/dict/esperanto med en lista över esperantoord i UTF-8-kodning. Listan kan användas av stavningskontroller och av program som look(1).']], 'x11-touchscreen-calibrator': ['Kalibrerare för pekskärmar i X Window System', ['Syftet är att automatiskt kalibrera pekskärmens koordinater.', 'Installera detta paket så körs det automatiskt i bakgrunden i X Window System.']], 'asclock-themes': ['Temafiler för ASclock, ett klockprogram', ['Detta paket tillhandahåller olika teman för ASclock-paketen, däribland ett klassiskt tema som efterliknar det ursprungliga ASclock-programmet.']], 'aspell-pa': ['Punjabi-ordlista (pa) för GNU Aspell', ['Detta paket innehåller de filer som krävs för stöd för punjabi (pa) i GNU Aspell.']]}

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
