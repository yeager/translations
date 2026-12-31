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
EXPECTED_SOURCE = {'libghc-these-dev': '7c0ca6600b0e38dc4f31f57bc79980539b9f250efd29f1d5413828641f245f95', 'r-base': '7fa185d41b9a44cd32b062178dd827638899d8e39947e8c49f4cd9462b8802b3', 'libsanlock-client1': 'b1826371bd610f3b0093f94ccd83f822562a86159392d692fa8e029199901eda', 'libghc-data-fix-dev': 'c40d51b445fa87fe1f98a51ca04ffe58e2bb5a58a3054630e1d3d2bad0391e50', 'libghc-time-compat-dev': '6ffe3c927bf9fad69626b1775879730d8a99b9fab011e3ca04b4d59a3868f05c', 'libghc-semialign-dev': '6f6594e6464533c7b04b4de9abc6f9d039712e434f63da052ca0c91b0b850eee', 'libscfg2': '862d8c4e1734436121f1e0e532eab7029cfe5ffece28b80a2f68dffd07536fe4', 'libvali1': 'b51c92b92f1dd0c47f941bf7217f3466cffeb4927a61bfe4f3b57d56e20730e5', 'libcamel1.2-dev': '9ec6f99d77541b416d8f230f9cf000dde2381abf6e81f46d58f863a05795272f'}  # gitleaks:allow - public source SHA256
TEXT = {'libghc-these-dev': ('datatyp för endera eller båda värdena', ['Paketet tillhandahåller datatypen `These a b’ som kan innehålla ett värde av endera typen eller värden av båda typerna. Den betraktas vanligen som en typ för ”inkluderande eller” (i kontrast till `Either a b’ som ”uteslutande eller”) eller som en typ för yttre sammanfogning (i kontrast till `(a, b)’ som inre sammanfogning).', 'Det främsta användningsområdet tillhandahålls av klassen Align, som representerar en generaliserad form av ”sammanfogning med utfyllnad” som kombinerar strukturer utan att korta av dem till storleken på den mindre inmatningen.', 'ChronicleT ingår också, en monadtransformator baserad på monadinstansen för `These a’, tillsammans med de vanliga hjälpmedlen för monadtransformatorer.', 'Detta paket tillhandahåller ett bibliotek för programspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']), 'r-base': ('GNU R – system för statistiska beräkningar och grafik', ['R är ett system för statistiska beräkningar och grafik. Det består av ett språk och en körmiljö med grafik, en felsökare, åtkomst till vissa systemfunktioner och möjlighet att köra program som lagrats i skriptfiler.', 'Utformningen av R har starkt påverkats av två befintliga språk, Becker, Chambers och Wilks S och Sussmans Scheme. Det resulterande språket liknar S till utseendet, medan den underliggande implementationen och semantiken kommer från Scheme.', 'Kärnan i R är ett tolkat programspråk som tillåter förgreningar och loopar samt modulär programmering med funktioner. De flesta funktioner som användaren ser i R är skrivna i R. För effektivitetens skull kan användaren anropa procedurer skrivna i C, C++ eller FORTRAN, och många av R:s kärnfunktioner gör det. R-distributionen innehåller funktionalitet för ett stort antal statistiska procedurer och underliggande tillämpade matematiska beräkningar. Det finns också en stor uppsättning funktioner som ger en flexibel grafisk miljö för olika slags datapresentationer.', "Dessutom finns flera tusen utökningspaket tillgängliga från CRAN, Comprehensive R Archive Network, många även som Debian-paket med namnet 'r-cran-<name>'.", 'Detta paket är ett metapaket som underlättar övergången från paketuppsättningen före 1.5.0 med dess större r-base-paket. När det väl installerats kan det säkert tas bort, och apt-get uppgraderar automatiskt dess komponenter vid framtida uppgraderingar. Paketet ger användare möjlighet att därefter endast installera r-base-core om de så önskar.']), 'libsanlock-client1': ('hanterare för låsning av delad lagring (klientbibliotek)', ['Sanlock ser till att en enskild disk inte kan användas av mer än en körande virtuell maskin åt gången, oavsett värddator i nätverket.', 'Detta paket innehåller det publika delade biblioteket för libvirt.']), 'libghc-data-fix-dev': ('fixpunktstyper och rekursionsscheman', ['Om du definierar ditt abstrakta syntaxträd som en fixpunktstyp får du viknings- och uppvikningsoperationer på köpet.', 'Detta paket tillhandahåller ett bibliotek för programspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']), 'libghc-time-compat-dev': ('kompatibilitet med old-time för paketet time', ['Detta paket tillhandahåller ett kompatibilitetslager med paketet old-time för det ”nya” paketet time.', 'Detta paket tillhandahåller ett bibliotek för programspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']), 'libghc-semialign-dev': ('typklasserna Align och Zip från den gemensamma förfadern Semialign', ['Detta Haskell-bibliotek implementerar klassen Semialign, som representerar en generaliserad form av ”sammanfogning med utfyllnad” som kombinerar strukturer utan att korta av dem till storleken på den mindre inmatningen.', 'Det visar sig att operationen zip passar väl in i Semialign och bildar en gitterliknande struktur.', 'Detta paket tillhandahåller ett bibliotek för programspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']), 'libscfg2': ('C-bibliotek för scfg', ['scfg är ett enkelt konfigurationsfilformat.', 'Konfigurationsfilen har ett direktiv per rad. Direktiv har ett namn följt av parametrar som avskiljs med blanksteg. Parametrar kan anges inom citattecken. Direktiv kan ha underordnade direktiv i block som avgränsas med ”{” och ”}”. Rader som börjar med ”#” är kommentarer.', 'Detta paket innehåller det delade C-biblioteket.']), 'libvali1': ('Varlink-implementation i C för ”vali”', ['vali är en Varlink-implementation i C och en kodgenerator.', 'Detta paket innehåller det delade C-biblioteket.']), 'libcamel1.2-dev': ('huvudfiler och statiskt bibliotek för libcamel', ['Detta paket innehåller huvudfiler och det statiska biblioteket för libcamel.', 'Camel är ett generiskt meddelandebibliotek. Det stöder det vanliga meddelandesystemet för att ta emot och skicka meddelanden. Det är bakändan för meddelanden i Evolution.', 'Evolution är Novell, Inc:s integrerade paket för e-post, kalender, uppgifter och adressbok.'])}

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
