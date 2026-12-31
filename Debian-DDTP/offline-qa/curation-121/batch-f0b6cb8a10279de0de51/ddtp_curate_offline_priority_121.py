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
EXPECTED_SOURCE = {'default-jre': '9b3564d9e339a69f73267530decfb93dba00e20d562b9e46b67399c6156ee563', 'libcpupower1': '9c1f321344ade3b588519ffad38681c4b8e0b898fa35c46e7df307be94ebba63', 'pluma': 'bf369075c4e06a0eaa40b694fe27560dbd64da18880b8f70b33049a20ce8da4d', 'pluma-common': 'febc106a75f3b8db03ea45566566575d2520a505c4c40b1347efbcb1f8d2352a', 'librhythmbox-core10': '4876aaf41a1d0531c749054b2d6dff2b92711553605c319f56540c3155e6f2ca', 'libshumate-1.0-1': '596a2647e6d28e71136f7e9ed672555fd0cffa6967089dd23aea4ac11804db12', 'libfontconfig-dev': '23bcfee1a38a17b06fc30ea4ed5b9d9d0b381d3ea0429d153ce51f569f907f51', 'libpoppler-qt6-3t64': '0197bd79e871cb2d771579057766d2b44599056b38e297c66280d3abcd3e1760', 'libshumate-common': 'c9b2653a8e441066566f77c2ea3c6d8807f48d72ba6a5c8b839983abfddf3b68', 'libjpeg62-turbo-dev': '19efc4e1ae57794a50e6dce1a9b0a909a731d75a5d1f803bc1affd793d35e673', 'python3-hyperlink': 'a78bac84199649840a23317d2e4f7bb872db79900cfbe67eedac3dfc009f5eb9', 'python3-incremental': '661133a109214841acef50d09556df35e03df61527ec33c1c9fa11ffa1609dc3', 'python3-constantly': '4c992ac4bb21c498aefbe384aaa506e85d96945eb6c3d38124458962c1542799', 'php-symfony-filesystem': 'e5a17466ceabfd683dc52949d53a859d5b50ee2d7a3eee1609bf5b769ffdfd9d'}  # gitleaks:allow - public source SHA256
TEXT = {'default-jre': ('standardkörmiljö för Java eller Java-kompatibel miljö', ['Detta beroendepaket pekar på den körmiljö för Java eller Java-kompatibla program som rekommenderas för denna arkitektur, vilket är openjdk-25-jre för riscv64.']), 'libcpupower1': ('verktyg för skalning av processorhastighet och spänning i Linux (bibliotek)', ['libcpupower är ett bibliotek för att undersöka och styra inställningar för cpufreq och cpuidle.', 'Detta paket innehåller det delade biblioteket.']), 'pluma': ('officiell textredigerare för MATE-skrivbordsmiljön', ['Pluma är en grafisk textredigerare som stöder de flesta vanliga redigeringsfunktioner och utökar dem med funktioner som inte brukar finnas i enkla textredigerare. Pluma stöder redigering av flera textfiler i ett fönster, ibland kallat flikar eller MDI.', 'Pluma stöder internationell text fullt ut genom att använda Unicode UTF-8-kodning i redigerade filer. Kärnfunktionerna omfattar syntaxmarkering av källkod, automatisk indragning samt utskrift och förhandsgranskning av utskrifter.', 'Pluma kan också utökas med insticksmoduler. Dessa ger för närvarande stöd för stavningskontroll, filjämförelse, visning av CVS-ändringsloggar och justering av indragningsnivåer.']), 'pluma-common': ('officiell textredigerare för MATE-skrivbordsmiljön (gemensamma filer)', ['Pluma är en grafisk textredigerare som stöder de flesta vanliga redigeringsfunktioner och utökar dem med funktioner som inte brukar finnas i enkla textredigerare. Pluma stöder redigering av flera textfiler i ett fönster, ibland kallat flikar eller MDI.', 'Pluma stöder internationell text fullt ut genom att använda Unicode UTF-8-kodning i redigerade filer. Kärnfunktionerna omfattar syntaxmarkering av källkod, automatisk indragning samt utskrift och förhandsgranskning av utskrifter.', 'Pluma kan också utökas med insticksmoduler. Dessa ger för närvarande stöd för stavningskontroll, filjämförelse, visning av CVS-ändringsloggar och justering av indragningsnivåer.', 'Detta paket innehåller de arkitekturoberoende filerna.']), 'librhythmbox-core10': ('stödbibliotek för musikspelaren Rhythmbox', ['Rhythmbox är ett lättanvänt program för uppspelning och hantering av musik som stöder en mängd ljudformat, däribland mp3 och ogg.', 'Detta paket innehåller kärnbiblioteket som används av Rhythmbox och program som samverkar med det.']), 'libshumate-1.0-1': ('GTK4-komponenter för inbäddade kartor', ['Det stöder ett flertal fria kartkällor såsom OpenStreetMap, OpenCycleMap, OpenAerialMap och Maps for free.']), 'libfontconfig-dev': ('generiskt bibliotek för typsnittskonfiguration – utvecklingsfiler', ['Fontconfig är ett bibliotek för konfiguration och anpassning av typsnitt som inte är beroende av X Window System. Det är utformat för att hitta typsnitt i systemet och välja dem enligt programmens krav.', 'Detta paket innehåller de statiska biblioteken och huvudfilerna som behövs för att utveckla program som använder fontconfig.']), 'libpoppler-qt6-3t64': ('bibliotek för PDF-rendering (delat bibliotek för Qt 6)', ['Poppler är ett bibliotek för PDF-rendering baserat på PDF-visaren Xpdf.', 'Detta paket tillhandahåller det Qt 6-baserade delade biblioteket för program som använder Qt 6-gränssnittet till Poppler.']), 'libshumate-common': ('GTK4-komponenter för inbäddade kartor – gemensamma filer', ['Det stöder ett flertal fria kartkällor såsom OpenStreetMap, OpenCycleMap, OpenAerialMap och Maps for free.', 'Detta paket innehåller gemensamma datafiler och översättningar.']), 'libjpeg62-turbo-dev': ('utvecklingsfiler för JPEG-biblioteket libjpeg-turbo', ['JPEG-biblioteket libjpeg-turbo är ett bibliotek för hantering av JPEG-filer.', 'libjpeg-turbo är en JPEG-kodek som använder SIMD-instruktioner (MMX, SSE2, NEON) för att påskynda grundläggande JPEG-komprimering och dekomprimering på x86-, x86-64- och ARM-system. JPEG-biblioteket libjpeg-turbo är API- och ABI-kompatibelt med IJG:s JPEG-bibliotek.', 'Detta paket innehåller det statiska biblioteket, huvudfiler och dokumentation.']), 'python3-hyperlink': ('oföränderliga, Python-anpassade och korrekta webbadresser', ['Hyperlink tillhandahåller en implementation av oföränderliga webbadresser helt i Python. Hyperlinks webbadresser bygger på RFC 3986 och 3987 och gör det enkelt att arbeta med både URI:er och IRI:er.', 'Detta paket tillhandahåller Python 3.x-modulen.']), 'python3-incremental': ('bibliotek för versionshantering av Python-projekt', ['Incremental är ett litet bibliotek som versionshanterar dina Python-projekt.', 'Detta paket tillhandahåller Python 3.x-modulen.']), 'python3-constantly': ('symboliska konstanter i Python', ['Ett bibliotek som ger stöd för symboliska konstanter. Det innehåller samlingar och konstanter med text-, tal- och bitflaggsvärden.', 'Ursprungligen twisted.python.constants från Twisted-projektet.', 'Detta paket tillhandahåller Python 3.x-modulen.']), 'php-symfony-filesystem': ('grundläggande filsystemverktyg för Symfony', ['Symfony Filesystem Component tillhandahåller grundläggande verktyg för arbete med filsystemet, såsom att skapa kataloger, ta bort filer eller lägga till symboliska länkar.', 'Symfony är ett PHP-ramverk, en uppsättning verktyg och en utvecklingsmetodik.'])}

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
