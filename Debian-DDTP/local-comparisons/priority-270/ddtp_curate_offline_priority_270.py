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
EXPECTED_SOURCE = {'libmatemixer-common': 'f8c9e911c088e23e5678c9c87605b120aabb5d1301bf970493d1a4100d3b06f6', 'python3-keyrings.alt': '3b503d272bdeb51e054f76ea872e37499edc26bdd952aab92b1448717a08154d', 'python3-pyu2f': 'a11b19790be1db9a219c70990cb64a969a657151251945ac7e2af1c5bde41f85', 'python3-opencv': 'fbfb5c584772a9a8ffc6f4d715e8d145eac222535ce972094644f3fd888b428a', 'python3-build': '1e136e91d249bab66c6f27da95456c0dd3b427891bc2b12985eaefb29ed3a9cc', 'caffeine': '4cafdaef7048feac1726a77dc45d4cac8e58279ad77caaede57e1ad7637b8756', 'kate-libs': 'd92ccf308796b45c3cfb80596212b9d96b947bfd95e1c770659b78afe999e161', 'libdevel-overloadinfo-perl': '570ea09336598a98f5f35a0a86da6deac9576e281677939694a8fa5bf5379be8', 'libxv-dev': '4579a0df78f18bf86cbb87b3c96e796787919994d8636556b0a2e0013b83c69a', 'djvulibre-bin': '1169315401370191bbb3db34205f27527fe5960bca8b1ea91457683220832994'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'libmatemixer-common': ['Mixerbibliotek för MATE Desktop (gemensamma filer)', ['Mixerbibliotek för MATE Desktop. Det tillhandahåller ett abstrakt API för åtkomst till mixerfunktioner i ljudsystemen PulseAudio, ALSA och OSS.', 'Detta paket innehåller de arkitekturoberoende filerna.']], 'python3-keyrings.alt': ['Alternativa bakändar för python3-keyring', ['Python-biblioteket keyring ger enkel åtkomst till systemets nyckelringstjänst från Python. Det kan användas i alla program som behöver säker lagring av lösenord.', 'Modulen keyrings.alt innehåller alternativa bakändar för python-keyring, framför allt filbakänden som inte behöver några externa tjänster för att fungera.', 'Nyckelringarna i detta paket kan medföra säkerhetsrisker eller andra konsekvenser. Dessa bakändar separerades från huvudprojektet keyring för att göra dem tillgängliga för dem som vill använda dem, men de avråds för allmän produktionsanvändning. Inkludera modulen och använd dess bakändar på egen risk.', 'Detta paket innehåller Python 3-versionen av keyrings.alt.']], 'python3-pyu2f': ['U2F-värdbibliotek helt i Python 3', ['pyu2f är ett Python-baserat U2F-värdbibliotek för Linux, Windows och macOS. Det tillhandahåller funktioner för att kommunicera med en U2F-enhet via USB.', 'pyu2f använder ctypes för att göra systemanrop direkt till USB HID-enheten. Det innebär att inga plattformsspecifika delade bibliotek behöver kompileras för att pyu2f ska fungera.']], 'python3-opencv': ['Python 3-bindningar till datorseendebiblioteket', ['Detta paket innehåller Python 3-bindningar till biblioteket OpenCV (Open Computer Vision).', 'Open Computer Vision Library är en samling algoritmer och exempelkod för olika datorseendeproblem. Biblioteket är kompatibelt med IPL (Intels Image Processing Library) och kan använda IPP (Intels Integrated Performance Primitives), om det finns, för bättre prestanda.', 'OpenCV tillhandahåller portabla lågnivådatatyper och operatorer samt en uppsättning funktioner på hög nivå för videoinhämtning, bildbehandling och bildanalys, strukturanalys, rörelseanalys och objektspårning, objektrekognition, kamerakalibrering och 3D-rekonstruktion.']], 'python3-build': ['Enkelt och korrekt PEP 517-byggverktyg (Python 3)', ['python-build anropar PEP 517-krokarna för att bygga ett distributionspaket. Det är ett enkelt byggverktyg som inte hanterar beroenden.', 'Detta paket installerar biblioteket för Python 3.']], 'caffeine': ['Förhindrar att skrivbordet blir inaktivt i helskärmsläge', ['Caffeine förhindrar att skrivbordet blir inaktivt när ett program körs i helskärmsläge. En skrivbordsindikator, ’caffeine-indicator’, tillhandahåller en manuell omkopplare, och kommandot ’caffeinate’ kan användas för att förhindra inaktivitet under den tid ett valfritt kommando körs.']], 'kate-libs': ['Bibliotek för Kate och KWrite', ['Kate är en kraftfull textredigerare som kan öppna flera filer samtidigt.', 'Detta paket innehåller de interna biblioteken som används av Kate och KWrite.']], 'libdevel-overloadinfo-perl': ['Modul för att undersöka överlagrade operatorer', ['Devel::OverloadInfo returnerar information om överlagrade operatorer för en given klass (eller ett objekt), däribland var i arvshierarkin överlagringarna deklareras och var koden som implementerar dem finns.']], 'libxv-dev': ['X11-bibliotek för videotillägget (utvecklingsheaderfiler)', ['libXv tillhandahåller ett klientgränssnitt i X Window System till XVideo-tillägget till X-protokollet.', 'XVideo-tillägget möjliggör accelererad videovisning. Hårdvaruadaptrar exponeras för klienter som kan rita i flera färgrymder, däribland YUV.', 'Detta paket innehåller utvecklingsheaderfilerna för biblioteket i libxv1. För den som inte utvecklar programvara har paketet troligen liten nytta.']], 'djvulibre-bin': ['Verktyg för bildformatet DjVu', ['Körbara program med verktyg för konvertering mellan DjVu och andra format.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
