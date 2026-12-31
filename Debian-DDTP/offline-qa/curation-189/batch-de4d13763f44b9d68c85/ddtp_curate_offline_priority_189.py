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
EXPECTED_SOURCE = {'pyzor': 'f07d59eaa11ffc982e6b357bf220288053d2f39367b9cbcd8bb8fd1955adb51a', 'xscreensaver-gl': 'e0ae35c3381815c244f510e85accfa184e49807a74660ad212bf0a9113fb184a', 'firejail': '7f6158b00fbc7a49adba3ddd9515012df9b6ac46f24f3c95d4deab49d2203ca3', 'goaccess': '47eff7b235d80fd093f8cd894dde317a87fb75ea7993408334c0b98f7e87e0c6', 'shorewall6': 'fe126e390364b6a3589a6edca6a2b03446fa5720c4794dc631f2778752707eeb', 'plink1.9': 'e422facc1fa3a17419e6acb9c33d904a81151f413ef255bd03a4c84de65b0b9c', 'imvirt': 'fd1607b1edd84af342d79f10bbb25c75aef792948e9a12efc27a7b26421e8636', 'ksirk': 'cd04c977aad0ac396cfbf4f68f376a34b12e32f44c6d7a4cba086dd1aa30de42'}  # gitleaks:allow - public source SHA256
TEXT = {'pyzor': ['skräppostfilter med ett gemensamt nätverk', ['Pyzor är ett samarbetsbaserat nätverkssystem för att upptäcka och blockera skräppost med hjälp av identifierande kontrollsummor för meddelanden.', 'Paketet innehåller både klient och server.', 'Klienten kan kontrollera mot en Pyzor-server om ett e-postmeddelande är känt som skräppost eller rapportera nya kontrollsummor för skräppost till servern.', 'Servern lagrar databasen med kontrollsummor och hanterar klienternas förfrågningar.', 'Pyzor är en ny implementation av Razor i Python.']], 'xscreensaver-gl': ['GL-skärmsläckarmoduler (Mesa) för skärmsläckargränssnitt', ['XScreenSaver är en modulär skärmsläckare och ett skärmlås för X11 som innehåller fler än 200 skärmsläckare.', 'Detta paket innehåller ett mindre urval 3D-skärmsläckarmoduler (OpenGL) från xscreensaver-samlingen. Paketet kan användas av xscreensaver och även av vissa andra skärmsläckarmotorer.', 'Detta är uppsättningen GL-skärmsläckare som levereras som standard: antinspect, antspotlight, atunnel, beats, blinkbox, bubble3d, chompytower, circuit, cityflow, covid19, crumbler, cubestack, cubestorm, cubetwist, cubocteversion, discoball, dymaxionmap, endgame, energystream, engine, esper, etruscanvenus, flipflop, flipscreen3d, flyingtoasters, gears, geodesic, geodesicgears, gflux, gibson, glblur, glcells, gleidescope, glknots, glmatrix, glschool, glslideshow, glsnake, gltext, headroom, hexstrut, hextrail, highvoltage, hydrostat, hypertorus, jigglypuff, kaleidocycle, kallisti, lavalite, lockward, mapscroller, maze3d, mirrorblob, moebius, moebiusgears, molecule, morph3d, nakagin, papercube, peepers, pipes, polyhedra, polytopes, projectiveplane, pulsar, quasicrystal, queens, raverhoop, razzledazzle, romanboy, sierpinski3d, skulloop, sonar, sphereeversion, spheremonics, splitflap, splodesic, squirtorus, stonerview, superquadrics, topblock, unicrud, vigilance, voronoi, winduprobot.', 'Fler visningslägen finns i paketen xscreensaver-data, xscreensaver-data-extra och xscreensaver-gl-extra.']], 'firejail': ['isoleringsmiljö för att begränsa programs körningsmiljö', ['Firejail är ett SUID-program för isolering som minskar risken för säkerhetsintrång genom att begränsa körningsmiljön för otillförlitliga program med hjälp av Linux namnrymder och seccomp-bpf. Det låter en process och alla dess underordnade processer få en egen vy av kärnans globalt delade resurser, exempelvis nätverksstacken, processtabellen och monteringstabellen.']], 'goaccess': ['logganalysator och interaktiv visare för Apache-webbservern', ['Visar snabbt användbar HTTP-statistik för systemadministratörer som behöver en visuell rapport i realtid.', 'Den insamlade informationen visas för användaren (systemadministratören) i ett visuellt, interaktivt fönster. Informationen omfattar följande:', 'Allmän statistik, bandbredd med mera\nFlest besökare\nBegärda filer\nBegärda statiska filer, bilder, swf, js med mera\nRefererande URL:er\n404 eller hittades inte\nOperativsystem\nWebbläsare och sökrobotar\nVärdar, omvänd DNS, IP-position\nHTTP-statuskoder\nRefererande webbplatser\nObegränsad loggfilsstorlek', 'GoAccess kan tolka båda Apaches loggformat, Common Log Format och Combined Log Format.']], 'shorewall6': ['Shoreline Firewall (IPv6-version), konfigurator för netfilter', ['Shorewall6 låter dig beskriva kraven på en brandvägg eller gateway med poster i en uppsättning konfigurationsfiler. Det läser filerna och konfigurerar med hjälp av verktyget iptables netfilter så att det motsvarar kraven.', 'Shorewall6 stöder ett brett utbud av router-, brandväggs- och gatewaytillämpningar, trafikformning och nästan alla typer av VPN.', 'Detta paket innehåller IPv6-stöd.']], 'plink1.9': ['verktyg för associationsanalys av hela genom', ['plink tar som indata data från SNP-chip (enbaspolymorfismer) för många individer och deras fenotypbeskrivning av en sjukdom. Det hittar associationer mellan enskilda eller par av DNA-varianter och en fenotyp och kan hämta SNP-annoteringar från en nätkälla.', 'SNP:er kan utvärderas var för sig eller parvis för association med sjukdomsfenotyperna. Gemensam undersökning av kopietalsvariationer stöds. Ett flertal statistiska tester har implementerats.', 'plink1.9 är en omfattande uppdatering av plink med nya algoritmer och metoder som är snabbare och använder mindre minne än den första versionen.', 'Observera att programmet fick namnet plink1.9 på grund av en namnkollision. Läs mer i /usr/share/doc/plink1.9/README.Debian.']], 'imvirt': ['identifierar flera virtualiseringstekniker', ['Detta Perl-skript försöker avgöra om det körs i en virtualiseringsbehållare.', 'I denna version kan det identifiera följande virtualiseringstekniker: ARAnyM\nKVM\nlguest\nLXC\nOpenVZ/Virtuozzo\nQEMU\nUML\nVMware GSX, ESX, Workstation\nVirtual PC/Virtual Server\nVirtualBox\nXen (paravirtualiserat och icke-paravirtualiserat)', 'Och många fler.']], 'ksirk': ['strategispelet Risk', ['KsirK är ett strategispel inspirerat av det välkända spelet Risk. Det är ett nätverksbaserat flerspelarspel med en AI. Målet är helt enkelt att erövra världen genom att angripa sina grannar med sina arméer. I början av spelet fördelas länderna mellan alla spelare. Varje land innehåller en armé som representeras av en infanterist. Varje spelare har några arméer att fördela till sina länder. Under varje omgång kan varje spelare angripa sina grannar och eventuellt erövra ett eller flera länder. I slutet av varje omgång får spelarna bonusarméer beroende på hur många länder de äger. Den spelare som har erövrat hela världen vinner.', 'Detta paket ingår i KDE:s spelmodul.']]}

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
  if name == 'goaccess':
   parts = long.split('\n .\n')
   parts[2] = '\n'.join('  - '+line for line in paras[2].splitlines())
   long = '\n .\n'.join(parts)
  if name == 'imvirt':
   parts = long.split('\n .\n')
   parts[1] = ' I denna version kan det identifiera följande virtualiseringstekniker:\n' + '\n'.join('  '+line for line in ['ARAnyM','KVM','lguest','LXC','OpenVZ/Virtuozzo','QEMU','UML','VMware GSX, ESX, Workstation','Virtual PC/Virtual Server','VirtualBox','Xen (paravirtualiserat och icke-paravirtualiserat)'])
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
