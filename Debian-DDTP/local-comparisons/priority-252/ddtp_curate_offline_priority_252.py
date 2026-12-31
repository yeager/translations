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
EXPECTED_SOURCE = {'python3.15-minimal': 'ae1e78fb3eab8496a8b84c2a565fe6c45188eaaf74ea25b1cdceeeda69e73e0e', 'wngerman': '7e78d8b31526e37a550a53e3e1df4365b74a2f8fa384d4b72e93290f34f375b1', 'jackd': '3fc1849cb5a5343c3e689e8c72a432286d4b6f42bbe3da9457478f62621ca24f', 'libsdbus-c++2': '48133154a13fde14aaf8a70cb8aa21fb905136804f192ed9fa6155108eb7fede', 'python3-redis': 'b7373427d748a15052658cdfd3e8a46bed7762daa4621de4321ec6484d275467', 'r-cran-triebeard': 'bbff37a736de6c989d8609efdf7d3a78cb14db2eddb8f6e6ac6d3faf312a6191', 'libvirt-dbus': '66ef6054a7b26712bec8e2e0f163f7add17a6b67a6abdfb57a2c516005cb7d0a', 'nm-tray-l10n': 'feb85a88c385d6ff8e9bf78b23e71ccd804c076fc139ef265f0446f6a9468e8c', 'ruby-power-assert': 'd359c346cbd5e78fafa1716c1cc66e53dfe5f9788a476d870fe468195d1b9049', 'aspell-es': '51d57719cfb24b000503c7a6ab3170dda2ee073799986b6d7da6cfd97a72e19b', 'ruby-test-unit': 'ab66dd2b056d0b7c5a90e2b2e37d01752db20527d70c14aff27216c5cb5db1a4', 'php-igbinary': '3a5f3d691a0acd051a18c3c8f20bc95dd59cba5460f6f5010618fcbb2fce3cee', 'libcowsql0': '1d85cc6c6d632512a498c74112461a660ac4a77c2885931cf3baaeddd05d0cf3'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'python3.15-minimal': ['Minimal del av Python-språket (version 3.15)', ['Detta paket innehåller tolken och några viktiga moduler. Det kan användas för vissa grundläggande uppgifter under systemstarten. Se /usr/share/doc/python3.15-minimal/README.Debian för en lista över modulerna i paketet.']], 'wngerman': ['Ordlista med ny tysk stavning', ['Detta är en ordlista med den nya tyska stavningen (de-DE-1996), som används sedan 1998-08-01 och är obligatorisk sedan 2005-08-01.', 'Den bygger på den välkända ordlistan hkgerman (med den gamla tyska stavningen, de-DE-1901, som finns i paketet wogerman), med många rättelser och tillägg.']], 'jackd': ['JACK Audio Connection Kit (standardpaket för servern)', ['JACK är en ljudserver med låg latens som låter flera program ansluta till en ljudenhet och dela ljud med varandra.', 'Detta tomma paket är beroende av den aktuella standardimplementationen av JACK.']], 'libsdbus-c++2': ['D-Bus-bibliotek på hög nivå för Linux i modern C++ (bibliotek)', ['sdbus-c++ är ett D-Bus-bibliotek på hög nivå för Linux som är utformat för att tillhandahålla ett uttrycksfullt och lättanvänt API i modern C++. Det lägger ytterligare ett abstraktionslager ovanpå sd-bus, en ny C-implementation av D-Bus från systemd.', 'Detta paket innehåller biblioteket.']], 'python3-redis': ['Python-bindningar för Redis, en beständig nyckelvärdesdatabas', ['Redis är en nyckelvärdesdatabas som liknar memcache, men data är beständiga. Redis har dessutom inbyggt stöd för att atomärt hantera och fråga datastrukturer såsom listor och mängder.', 'Data lagras helt i minnet och skrivs regelbundet till disk.', 'Detta paket innehåller Python-bindningar för Redis.']], 'r-cran-triebeard': ['Radixträd för GNU R i Rcpp', ['Radixträd, även kallade tries, är nyckelvärdesstrukturer optimerade för effektiva uppslagningar och har liknande syfte som hashtabeller. triebeard tillhandahåller en implementation av radixträd för programmering i R och utveckling av paket med Rcpp.']], 'libvirt-dbus': ['Bindningar till libvirts D-Bus-API', ['Libvirt är en verktygslåda i C för att använda virtualiseringsfunktionerna i nyare versioner av Linux och andra operativsystem. Bibliotekets mål är att tillhandahålla ett långsiktigt stabilt C-API för olika virtualiseringsmekanismer. Det stöder för närvarande QEMU, KVM, XEN, OpenVZ, LXC och VirtualBox.', 'Detta paket ger åtkomst till libvirt-API:t via D-Bus.']], 'nm-tray-l10n': ['Språkpaket för nm-tray', ['nm-tray är ett enkelt gränssnitt till NetworkManager med en informationsikon i systembrickan, liknande exempelvis nm-applet.', 'Detta paket innehåller de översättningsfiler som nm-tray behöver.']], 'ruby-power-assert': ['Bibliotek som visar värden för variabler och metodanrop i ett uttryck', ['Power Assert visar varje variabels och metodanrops värde i uttrycket. Det är användbart vid testning för att visa vilket värde som var fel när villkoret inte uppfylldes.']], 'aspell-es': ['Spansk ordlista för aspell', ['Detta är den spanska ordlistan för stavningskontrollprogrammet aspell. Den bygger på en ispell-ordlista sammanställd av Santiago Rodriguez och Jesus Carretero.']], 'ruby-test-unit': ['Ramverk för enhetstestning i Ruby', ['Test::Unit (test-unit) är ett ramverk för enhetstestning i Ruby baserat på xUnit-principerna. Det gör det möjligt att skriva tester, kontrollera resultat och automatisera testning i Ruby.', 'Observera att denna version av Test::Unit åsidosätter den version som eventuellt medföljer Ruby-tolken.']], 'php-igbinary': ['igbinary-serialiserare för PHP', ['Igbinary är en direkt ersättare för PHP:s standardserialiserare. I stället för en tids- och utrymmeskrävande textrepresentation lagrar igbinary PHP-datastrukturer i ett kompakt binärt format. Besparingarna är betydande vid användning av memcached eller liknande minnesbaserad lagring för serialiserade data.', 'Detta är ett tomt paket som är beroende av standardversionen av PHP.']], 'libcowsql0': ['Inbäddningsbar, replikerad och feltolerant SQL-motor – delat bibliotek', ['Inbäddningsbar SQL-databasmotor med hög tillgänglighet och automatisk redundansväxling.', 'Biblioteket cowsql utökar SQLite med ett nätverksprotokoll som kan koppla samman olika instanser av ditt program så att de fungerar som ett kluster med hög tillgänglighet, utan beroende av externa databaser. Namnet ”cowsql” syftar löst på begreppet ”pets vs. cattle”, eftersom det i regel går bra att ta bort eller bygga om en enskild nod i ett program som använder cowsql för datalagring.', 'Detta paket innehåller C-biblioteket som behövs för att köra program som använder cowsql.']]}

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
