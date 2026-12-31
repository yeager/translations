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
EXPECTED_SOURCE = {'uhd-host': '3a15aee8e80e3cadccbc9d65a3a361c658ce996e31a6989bdfdc6c13e79664c5', 'winregfs': '93198dff40cb942fd8ff4a9819b6159e7345d6bec72fc2acfcbfecdd5f8b6362', 'depthcharge-tools': '6962f71ad4656eee2d30d5d9ee1b2701b6b4a93a5b9f7a21ff5474cbd03c44a7', 'fwlogwatch': 'c60489f0fb0a5b3cf68a04b5b84a996794144359db202855c74f7ac5207a8222', 'texlive-metapost': '6a754c771eac23dc60e3d48f65b5d4d095abb9975b68832edb9f76581069e10c'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'uhd-host': ['Universell maskinvarudrivrutin för Ettus Research-produkter – värdprogram', ['Värdverktyg för Universal Hardware Driver för Ettus Research-produkter.', 'De enheter som stöds innehåller analoga radiomottagar- och sändarkretsar samt digitala gränssnitt för att ta emot och skicka signaler till och från en programvarudefinierad radio som körs på värddatorn.', 'Detta paket innehåller programmet uhd_find_devices för att hitta och konfigurera ansluten kringutrustning, programmet uhd_usrp_probe för att visa maskinvarukonfigurationen samt Doxygen-genererad dokumentation.']], 'winregfs': ['FUSE-filsystem för Windows-registret', ['Winregfs är en FUSE-baserad filsystemsdrivrutin som gör det möjligt att komma åt Windows-registerfiler som vanliga filsystem. När registerfilerna har monterats kan de redigeras med vanliga skalskript och kommandoradsverktyg.', 'fsck.winregfs söker igenom en Windows-registerfil efter problem som tyder på skador orsakade av maskinvara eller programvara genom att rekursivt läsa strukturerna för nycklar och värden i registerfilen.', 'Detta paket tillhandahåller kommandona mount.winregfs och fsck.winregfs. Winregfs är användbart för penetrationstestare, etiska hackare och forensiker.']], 'depthcharge-tools': ['Verktyg för integrering med ChromeOS fast programvara och starthanterare', ['Den inbyggda programvaran på ChromeOS-enheter har en egen implementation av verifierad uppstart som bara kan starta från särskilda avbildningar skrivna till partitioner av en viss typ. Detta paket tillhandahåller verktyg som skapar dessa avbildningar för det körande systemet och hanterar partitionerna.', 'På ChromeOS-enheter tillhandahåller detta även krokar som håller Debian startbart med den fasta programvarans egen metod för verifierad uppstart genom att automatiskt bygga startavbildningar och skriva dem till lämpliga partitioner när en kärna eller en initramfs ändras.']], 'fwlogwatch': ['Analysverktyg för brandväggsloggar', ['fwlogwatch skapar sammanfattningar av loggar från ipchains, netfilter/iptables, ipfilter, Cisco IOS och Cisco PIX i text- och HTML-format och har många alternativ för att hitta och visa relevanta mönster i anslutningsförsök. Med de data som hittas kan det även generera anpassningsbara incidentrapporter från en mall och skicka dem till missbrukskontakter på de berörda platserna eller till CERT-samordningscentraler. Slutligen kan det också köras som en tjänst och rapportera avvikelser eller starta motåtgärder.']], 'texlive-metapost': ['TeX Live: MetaPost- och Metafont-paket', ['Detta paket innehåller följande CTAN-paket:', 'automata -- Tillståndsmaskiner, grafer och träd i MetaPost', 'bbcard -- Bingokort med nonsenstext, kalendrar och basebollresultat', 'blockdraw_mp -- Blockdiagram och bindningsgrafer med MetaPost', 'bpolynomial -- Rita polynom av högst tredje graden', 'cmarrows -- MetaPost-pilar och klamrar i stilen Computer Modern', 'drv -- Härledningsträd med MetaPost', 'dviincl -- Infoga en DVI-sida i MetaPost-utdata', 'emp -- Bädda in MetaPost-figurer i ett dokument', 'epsincl -- Infoga EPS i MetaPost-figurer', 'expressg -- Diagram med rutor, linjer och kommentarer', 'exteps -- Infoga EPS-figurer', 'featpost -- MetaPost-makron för 3D', 'feynmp-auto -- Automatisk bearbetning av feynmp-grafik', 'fiziko -- Ett MetaPost-bibliotek för fysikboksillustrationer', 'garrigues -- MetaPost-makron för att återge Garrigues påsknomogram', 'gmp -- Möjliggör integrering av MetaPost-bilder och LaTeX', 'hatching -- MetaPost-makron för skraffering av slutna banor', 'hershey-mp -- MetaPost-stöd för Hershey-typsnittsformatet', 'huffman -- Rita binära Huffmanträd med MetaPost och METAOBJ', 'latexmp -- Gränssnitt för LaTeX-baserad typsättning i MetaPost', 'mcf2graph -- Rita kemiska strukturdiagram med MetaPost', 'metago -- MetaPost-utdata av Gopositioner', 'metaobj -- MetaPost-paket med objekt på hög nivå', 'metaplot -- Makron för hantering av diagram', 'metapost -- En utveckling av Metafont för att skapa grafik', 'metapost-colorbrewer -- En implementation av färgerna från colorbrewer2.org för MetaPost', 'metauml -- MetaPost-bibliotek för typsättning av UML-diagram', 'mfpic -- Rita Metafont/Post-bilder från (La)TeX-kommandon', 'mfpic4ode -- Makron för att rita riktningsfält och lösningar till ODE:er', 'minim-hatching -- Skapa plattsättningsmönster med minim-mp-processor', 'mp-gears -- Rita system av kugghjul med MetaPost', 'mp-geom2d -- Plangeometri med MetaPost', 'mp-neuralnetwork -- Rita artificiella neurala nätverk med MetaPost och METAOBJ', 'mp3d -- 3D-animationer', 'mparrows -- MetaPost-modul med olika typer av pilspetsar', 'mpattern -- Mönster i MetaPost', 'mpchess -- Rita schackbräden och positioner med MetaPost', 'mpcolornames -- Utöka listan över fördefinierade färgnamn', 'mpgraphics -- Bearbeta och visa MetaPost-figurer direkt i texten', 'mpkiviat -- MetaPost-paket för att rita Kiviatdiagram', 'mptrees -- Sannolikhetsträd med MetaPost', 'piechartmp -- Rita cirkeldiagram med MetaPost', 'repere -- MetaPost-makron för matematiklärare på gymnasienivå', 'roex -- Metafont-PostScript-konverteringar', 'roundrect -- MetaPost-makron för konfigurerbara rundade rektanglar med valfri text', 'shapes -- Rita polygoner, inåtgående stjärnor och bråkdelar av cirklar med MetaPost', 'slideshow -- Bildspel', 'splines -- MetaPost-makron för ritning av kubiska splinekurvor', 'suanpan -- Rita kinesiska kulramar med MetaPost', 'textpath -- Ställa in text längs en bana med MetaPost', 'threeddice -- Skapa bilder av tärningar i tre dimensioner med MetaPost']]}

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
