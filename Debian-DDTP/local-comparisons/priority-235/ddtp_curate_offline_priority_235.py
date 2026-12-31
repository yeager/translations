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
EXPECTED_SOURCE = {'blender-data': '0d55b7f0f2290d42518ded0585e0bb0fbae92ae9e7dfe2ca1d959e93c052eb83', 'xapp-symbolic-icons': '8e620807c09a63305157a33fc518567527bd547203bd0730c24fcf10afc8312c', 'elpa-markdown-mode': '8b4793bbb67caec0024e59ec550828a9b7a4f1cacd40ff1f22b4fc7bf44c9b8c', 'emacs-nox': 'fa7df85927303b47a852d796e8563fe639fa04320a7a6a22bf0f551cd7223cbb', 'libdigest-bubblebabble-perl': 'd23b4f12b02eaedae9d2388728763cd57a2f0b2269ac1a5e9ec6a6646a7168b4', 'libtiff-tools': 'e91ac6bc8e97636d73c1399c416dd4b7e0ea4f6fbeb250366342519879caf274', 'python3-docopt': '26136cbc617c13ec7aa937221f2ff0be74e67b330843f5194cfa04866facbcd9', 'unclutter': 'd36e6af68f6908d367360933a12930b97ccfe884914f825e523d6f9fd54b0216'}
TEXT = {'blender-data': ['Mycket snabb och mångsidig 3D-modellerare och renderare – datapaket', ['Blender är en integrerad 3D-svit för modellering, animering, rendering, efterbearbetning, interaktivt skapande och uppspelning av spel. Blender har ett eget användargränssnitt som är helt implementerat i OpenGL och utformat för hög hastighet. Python-bindningar finns för skriptning. Import och export av populära filformat som 3D Studio och Wavefront Obj implementeras av gemenskapen i skript. Stillbilder, animationer, modeller för spel eller andra tredjepartsmotorer och interaktivt innehåll i form av en fristående binärfil är vanliga resultat av arbete i Blender.', 'Det här paketet innehåller dokumentation, bibliotek och bilder för Blender.']], 'xapp-symbolic-icons': ['Uppsättning symboliska ikoner för GTK-program', ['Detta paket innehåller en uppsättning symboliska ikoner som ersätter den GNOME-specifika uppsättningen Adwaita. Alla ikoner har prefixet xsi- och placeras i /usr/share/icons/hicolor. Ikonnamnen följer i stora drag namnen i Adwaita.']], 'elpa-markdown-mode': ['Läge för redigering av Markdown-formaterade textfiler i GNU Emacs', ['Läget erbjuder syntaxmarkering och kortkommandon för redigering, kompilering och förhandsgranskning av Markdown. Det har allmänt stöd för olika Markdown-varianter, stöder Markdown 1.0 och CommonMark och innehåller ett särskilt huvudläge för GFM (GitHub Flavoured Markdown).', "Som standard använder markdown-mode markdown, discount eller libtext-markdown-perl för HTML-förhandsgranskning och export genom att anropa /usr/bin/markdown. Observera att de ger något olika resultat, till exempel exporteras apostrofer som ” ' ” respektive ” ’ ”. De kan också hantera avvikelser från CommonMark-specifikationen på olika sätt, till exempel vad som identifieras som en underlista i stället för en efterföljande listpost.", 'Om ”defcustom markdown-command” anpassas kan det också fås att fungera med pandoc, libtext-multimarkdown-perl eller python3-markdown. Användning av pandoc gör också flera andra konfigurationsalternativ tillgängliga. Se README.md och customize-mode för mer information.']], 'emacs-nox': ['Textredigeraren GNU Emacs (utan grafiskt gränssnitt)', ['GNU Emacs är en utbyggbar textredigerare med inbyggd dokumentation. Detta paket innehåller en version av Emacs som kompilerats utan stöd för X och endast tillhandahåller ett textbaserat terminalgränssnitt.']], 'libdigest-bubblebabble-perl': ['Perl-modul för att skapa fingeravtryck i bubble babble-format', ['Digest::BubbleBabble tar en meddelandesammandragning, skapad med någon av algoritmerna MD5 och SHA-1, och skapar ett fingeravtryck av den i bubble babble-format. Bubble babble är en metod för att återge en meddelandesammandragning som en sträng av ”riktiga” ord för att göra fingeravtrycket lättare att komma ihåg. Orden är inte nödvändigtvis riktiga, men de liknar ord mer än vad en sträng med hexadecimala tecken gör.', 'Fingeravtryck i bubble babble-format används av SSH2-sviten och därmed även av Net::SSH::Perl, Perl-implementeringen av SSH, för att visa lättmemorerade nyckelfingeravtryck. Nyckeln, en DSA- eller RSA-nyckel, konverteras till textform, bearbetas med Digest::SHA och körs genom bubblebabble för att skapa nyckelfingeravtrycket.']], 'libtiff-tools': ['Verktyg för bearbetning och konvertering av TIFF-filer', ['libtiff är ett bibliotek som ger stöd för Tag Image File Format (TIFF), ett vanligt format för lagring av bilddata. Det här paketet innehåller verktyg för att konvertera TIFF-bilder till och från andra format samt verktyg för att göra enkla ändringar av TIFF-bilder. Se även libtiff-opengl.']], 'python3-docopt': ['Språk för beskrivning av kommandoradsgränssnitt (Python 3)', ['docopt hjälper dig att definiera ett gränssnitt för ditt kommandoradsprogram och automatiskt generera en parser för det. Dess gränssnittsbeskrivningar bygger på en formalisering av standardkonventionerna i hjälpmeddelanden och manualsidor.', 'Detta är den Python 3-kompatibla versionen av paketet.']], 'unclutter': ['Döljer muspekaren i X efter en period av inaktivitet', ['unclutter döljer muspekaren i X när du inte behöver den, så att den inte är i vägen. Du behöver bara flytta musen för att återställa muspekaren.', 'Detta är den ursprungliga implementationen av unclutter från 1990-talet som fungerar bra med klassiska X11-program. För en modernare implementation som fungerar bättre med vissa modernare program och gränssnittsbibliotek, se unclutter-xfixes.']]}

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
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
