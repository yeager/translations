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
EXPECTED_SOURCE = {'tigervnc-common': '615b86815cb035ca9d4c11d343ae5619e9eafc3c79960b65387c10621797b797', 'gir1.2-pluma-1.0': 'cf57cf6bc9102c00b13a80564d4e9ba12c494088f05f02660f449815ad7e6090', 'gnuplot-data': '962ae308d8391f2c792edf41816edf59f4c5889a583a82637d6237320e819d64', 'libmujs3': '65ae7616926c1f8d05f2594c468a94e8a1d0cc831a8683c0fe602d88156055f3', 'bup': '97d8b4da91ea736019437d0d1c2089b8598b30f1395677d9dcf0fe09197e9b31', 'libqb-tools': '34720f64c7ffc3c4a36a41467871564435d961f7255c56e5f9ef215501f3ada6', 'gir1.2-geocodeglib-2.0': '270b98951ca1aa7c2d19aa66405d62f48a03d4da3830184621dfdfea60ce0b07', 'python3-hyperframe': 'f1cd681451b93b35923979d86ba05c046c5d11ae67bb6c48f7e0988b21ed93f6', 'qml6-module-org-kde-plasma-clock': '83ec4e003a0f6aa71a7b7d44e49ecaaf2c6fea12f94637281b1fe57be03aa13d'}  # gitleaks:allow - public source SHA256
TEXT = {'tigervnc-common': ('virtuell nätverksdator – gemensam programvara för servrar', ['VNC står för Virtual Network Computing. Det är i huvudsak ett system för fjärrvisning som gör det möjligt att visa en datormiljö från många olika datorarkitekturer, även över internet och inte bara på den egna datorn. För detta ändamål implementerar det en klient/server-modell.', 'Detta paket tillhandahåller gemensam infrastruktur för paketen tigervnc-scraping-server och tigervnc-standalone-server samt verktyget vncconfig, som bör köras i den skrivbordsmiljö som VNC tillhandahåller.']), 'gir1.2-pluma-1.0': ('GObject-introspektionsdata för Pluma', ['Pluma är en grafisk textredigerare som stöder de flesta vanliga redigeringsfunktioner och utökar dem med funktioner som inte brukar finnas i enkla textredigerare. Pluma stöder redigering av flera textfiler i ett fönster, ibland kallat flikar eller MDI.', 'Pluma stöder internationell text fullt ut genom att använda Unicode UTF-8-kodning i redigerade filer. Kärnfunktionerna omfattar syntaxmarkering av källkod, automatisk indragning samt utskrift och förhandsgranskning av utskrifter.', 'Pluma kan också utökas med insticksmoduler. Dessa ger för närvarande stöd för stavningskontroll, filjämförelse, visning av CVS-ändringsloggar och justering av indragningsnivåer.', 'Detta paket innehåller introspektionsdata för Pluma.', 'De kan användas av paket som använder GIRepository-formatet för att generera dynamiska bindningar.']), 'gnuplot-data': ('interaktivt ritprogram för kommandoraden – datafiler', ['Gnuplot är ett portabelt, interaktivt verktyg för att rita data och funktioner från kommandoraden. Det stöder många utdataformat, däribland drivrutiner för många skrivare, (La)TeX, (x)fig och PostScript. Utdata för X11 finns i gnuplot-x11.', 'Datafiler och egendefinierade funktioner kan bearbetas med det interna C-liknande språket. Det kan utföra utjämning, spline-anpassning och olinjära anpassningar samt arbeta med komplexa tal.', 'Detta paket innehåller datafiler som används av -nox, -x11 och -qt.']), 'libmujs3': ('lättviktig JavaScript-tolk', ['MuJS är en lättviktig JavaScript-tolk som är utformad för att bäddas in i annan programvara och utöka den med skriptfunktioner.', 'MuJS utformades med fokus på liten storlek, korrekthet och enkelhet. Detta paket innehåller det delade körbiblioteket.']), 'bup': ('effektivt säkerhetskopieringsverktyg baserat på git', ['bup är ett säkerhetskopieringsverktyg som lagrar säkerhetskopior i ett system byggt kring gits packfilsformat.']), 'libqb-tools': ('bibliotek med högpresterande klient- och serverfunktioner (verktyg)', ['libqb tillhandahåller en uppsättning återanvändbara klient- och serverfunktioner med hög prestanda. Det erbjuder högpresterande loggning, spårning, IPC och pollning. Funktionerna hämtades ursprungligen från Corosync-paketet för klusterkommunikation för att göra dem tillgängliga för andra projekt.', 'Detta paket innehåller verktyget qb-blackbox, som skriver ut loggar som registrerats med libqb:s blackbox-mekanism.']), 'gir1.2-geocodeglib-2.0': ('introspektionsdata för geocode-glib', ['Geocode-glib gör det möjligt att utföra geokodning (från ett platsnamn till longitud och latitud) och omvänd geokodning (från koordinater till ett platsnamn) med tjänsten Nominatim.', 'Detta bibliotek bör användas i stället för Geoclues D-Bus-API för geokodning och omvänd geokodning.', 'Detta paket innehåller GObject-introspektionsdata för geocode-glib.']), 'python3-hyperframe': ('HTTP/2-ramar i ren Python-kod', ['Denna modul innehåller kod helt skriven i Python som kan avkoda en binär ström till HTTP/2-ramar.', 'Detta är versionen för Python 3 av paketet.']), 'qml6-module-org-kde-plasma-clock': ('QML-datumtidsmotor för Plasma', ['Plasma Workspace används som bas för Plasma Desktop, Mobile och Bigscreen. Det innehåller gemensamma KCM-konfigurationsgränssnitt, miniprogram och flera bibliotek.', 'Denna enkla datumtidsmotor följer internt systemets tidszon så att anroparen får information om den gällande tidszonen oavsett hur den definierats.'])}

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
