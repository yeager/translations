#!/usr/bin/env python3
"""Correct explicitly identified untranslated revisions from batch 473."""
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha,correct_one,append,review_count
from ddtp_queue_review_corrected import canon,queue_item
from ddtp_promote_workbench import wrap
from ddtp_send_parallel import validate,verify_description
from ddtp_surface_language import issues
from ddtp_workbench_semantic_stage import compare_draft_group,source_held
from ddtp_content_scope import requires_scope_review

ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-batch473-language-correction-001.json'
LOG=BATCH.with_suffix('.jsonl')
SEM=ROOT/'DDTP-batch473-language-correction-001-semantic.json'
FIXES={
'r-cran-prodlim':('Produktgränsskattning för censurerad händelsehistorik',[
 'Snabb och användarvänlig implementation av icke-parametriska skattare för analys av censurerad händelsehistorik (överlevnadsanalys). Metoderna Kaplan–Meier och Aalen–Johansen ingår.']),
'libverto-libev1t64':('Abstraktion av händelseslingor för bibliotek – libev',[
 'Libverto skiljer biblioteken från den specifika händelseslinga som ett program väljer. Det tillhandahåller ett asynkront programmeringsgränssnitt som är oberoende av en viss händelseslinga och låter program ansluta gränssnittet till valfri händelseslinga.',
 'Det här paketet innehåller stöd för händelseslingan libev.']),
'libverto1t64':('Abstraktion av händelseslingor för bibliotek – körningsbibliotek',[
 'Libverto skiljer biblioteken från den specifika händelseslinga som ett program väljer. Det tillhandahåller ett asynkront programmeringsgränssnitt som är oberoende av en viss händelseslinga och låter program ansluta gränssnittet till valfri händelseslinga.',
 'Det här paketet innehåller det huvudsakliga körningsbiblioteket.']),
'r-cran-rcmdcheck':('Kör ”R CMD check” från R och hämtar resultaten',[
 'Kör ”R CMD check” programmatiskt från R och hämtar resultaten från de enskilda kontrollerna.']),
'mediawiki':('Webbplatsmotor för samarbete',[
 'MediaWiki är en wikimotor, ett program för att skapa en webbplats som redigeras gemensamt. Det är utformat för att hantera stora webbplatser med biblioteksliknande dokumentsamlingar och stöder bland annat uppladdning av bilder och ljud, flerspråkigt innehåll, automatisk generering av innehållsförteckningar och mallar.',
 'Det håller också reda på ändringar så att användare kan få aviseringar, visa skillnader och återställa redigeringar. Systemet har många andra funktioner och kan enkelt utökas.']),
'node-d3-color':('Färgrymder! RGB, HSL, Cubehelix, Lab och HCL (Lch)',[
 'Även om webbläsaren förstår mycket om färger ger den begränsad hjälp med att manipulera färger via JavaScript. Modulen d3-color tillhandahåller därför representationer av olika färgrymder för att ange, konvertera och manipulera färger. Se även d3-interpolate för färginterpolering.',
 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']),
'r-cran-cowplot':('Enkel diagramstil och diagramannoteringar för ggplot2 i GNU R',[
 'Praktiska tillägg och ändringar till paketet ggplot2. Paketet gör det särskilt enkelt att kombinera flera ggplot2-diagram till ett enda och märka dem med bokstäver, till exempel A, B och C, vilket ofta behövs i vetenskapliga publikationer. Det innehåller också ett enkelt och rent tema som används i Wilkes laboratorium. Därav namnet Claus O. Wilke’s plot package.']),
'luanti':('Sandlådespel med block och en oändlig värld för flera spelare',[
 'Luanti är ett Minecraft-inspirerat spel som har skrivits från grunden och licensierats under LGPL (version 2.1 eller senare). Det stöder både överlevnads- och kreativt läge samt flerspelarläge, dynamisk belysning och en ”oändlig” kartgenerator.']),
'rear':('Ramverk för katastrofåterställning på fysisk maskinvara och systemmigrering',[
 'Det är ett modulärt ramverk med många färdiga arbetsflöden för vanliga situationer. Relax-and-Recover skapar en startbar avbildning som kan partitionera om systemet. Därefter inleder den en återställning från säkerhetskopian. Återställning till annan maskinvara är möjlig. Relax-and-Recover kan därför även användas som migreringsverktyg.']),
'r-cran-spatstat.data':('Datauppsättningar för paketet r-cran-spatstat',[
 'Det här paketet innehåller alla datauppsättningar för paketet r-cran-spatstat. De har skilts ut av uppströmsprojektet och tillhandahålls därför även som ett separat paket i Debian.']),
'r-cran-deoptimr':('GNU R-paket för differential evolution i ren R',[
 'Paketet DEoptimR tillhandahåller en implementation helt i R av jDE-varianten av den stokastiska algoritmen differential evolution för global optimering av olinjära programmeringsproblem.'])
}

def main():
 if LOG.exists():raise RuntimeError('Prior writes require reconciliation')
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('yeager'):raise RuntimeError('Yeager session required')
 originals={r['package']:r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-473.json').read_text())}
 rows=[];counts={}
 for name,(short,paras) in FIXES.items():
  prior=originals[name];q=queue_item(client,name)
  if not q:print(name,'not pending',flush=True);continue
  p=client.get_review_page(name)
  if (p['owner']!='yeager' or canon(p['short_orig'])!=canon(prior['original_short'])
      or canon(p['long_orig'])!=canon(prior['original_long'])
      or canon(p['short_trans'])!=canon(prior['candidate_short'])
      or canon(p['long_trans'])!=canon(prior['candidate_long'])):
   print(name,'revision changed; deferred',flush=True);continue
  row=dict(package=name,original_short=p['short_orig'],original_long=p['long_orig'],
   source_sha256=sha(p['short_orig'],p['long_orig']),
   translation_sha256=sha(p['short_trans'],p['long_trans']),
   candidate_short=short,candidate_long='\n .\n'.join(map(wrap,paras)),
   language_checked=True,advisory_only=True)
  if (source_held(row) or requires_scope_review(row['original_short'],row['original_long'])
      or issues(row)):raise ValueError(name+': source or language gate')
  validate(row);rows.append(row);counts[name]=review_count(q.get('note'))
  time.sleep(15)
 if not rows:return
 BATCH.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 report=BATCH.with_name(BATCH.stem+'-alla-granskningar.json')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(BATCH)],check=True)
 qa=json.loads(report.read_text())
 if qa['batch_sha256']!=hashlib.sha256(BATCH.read_bytes()).hexdigest():
  raise ValueError('Stale QA')
 checks={r['package']:r for r in qa['rows']}
 jobs=[(r,BATCH.name) for r in rows if checks[r['package']]['all_five_reports_current']
       and not checks[r['package']]['lint_errors']
       and checks[r['package']]['candidate_sha256']==candidate_sha(r)]
 results=compare_draft_group(jobs) if jobs else []
 SEM.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
 by_name={r['package']:r for r in results}
 for row in rows:
  name=row['package'];e=by_name.get(name,{})
  if e.get('status')!='compared' or e.get('candidate_sha256')!=candidate_sha(row):
   print(name,'comparison needs check',flush=True);continue
  desc=verify_description(row,delay=15);time.sleep(15)
  base=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
            description_id=desc,account='yeager')
  append(LOG,dict(base,status='attempt_started',timestamp=time.time()))
  try:
   result=correct_one(client,'yeager',row,owner_edit=True,expected_owner='yeager',
                      expected_review_count=counts[name])
   append(LOG,dict(base,**result,timestamp=time.time()))
   print(name,result['status'],flush=True)
  except Exception as exc:
   append(LOG,dict(base,status='needs_check',error_type=type(exc).__name__,timestamp=time.time()))
   print(name,'needs_check',type(exc).__name__,flush=True)
  time.sleep(15)
if __name__=='__main__':main()
