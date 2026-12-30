#!/usr/bin/env python3
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
T={
'libocct-ocaf-7.9':('Open CASCADE Technology – programspecifika data och funktioner',[
'Open CASCADE Technology är en svit för yt- och solidmodellering i 3D, visualisering, datautbyte och snabb programutveckling. Det är en plattform för utveckling av program för numerisk simulering, däribland CAD/CAM/CAE, AEC och GIS, samt PDM-program.',
'Detta paket tillhandahåller tjänster från Open CASCADE Application Framework.',
'Detta paket innehåller följande delade bibliotek:',
'TKCDF TKLCAF TKCAF TKBinL TKXmlL TKBin TKXml TKStdL TKStd TKTObj TKBinTObj TKXmlTObj TKVCAF']),
'librime-plugin-octagram':('Rime-inmatningsmotor – insticksprogrammet octagram',[
'RIME är en förkortning av Rime Input Method Engine.',
'RIME är en lätt och utbyggbar inmatningsmotor som stöder olika inmatningsscheman, däribland glyphbaserade och romaniseringsbaserade metoder samt metoder för kinesiska dialekter. Den kan sätta samman fraser och meningar och ge mycket träffsäkra resultat på traditionell kinesiska. RIME:s plattformsoberoende kärnbibliotek är skrivet i C++ och fungerar på olika plattformar med hjälp av operativsystemspecifika omslag.',
'Detta paket tillhandahåller insticksprogrammet octagram för RIME. Det ger ytterligare funktioner för grammatikkontroll.']),
'python3-pyperclip':('Plattformsoberoende urklippsmodul för Python 3',[
'Detta är en plattformsoberoende Python 3-modul för att kopiera till och klistra in från urklipp.',
'Den hanterar för närvarande bara klartext.',
'Detta är Python 3-versionen av paketet.']),
'libandroid-json-java':('Android-omimplementering av json.org med ofri licens',[
'Json.org är ett populärt Java-bibliotek för att tolka och skapa JSON-strängar, utvecklat av Douglas Crockford som är författare till JSON-standarden. Hans implementation är dock inte fri programvara[1].',
'Därför gjorde Android-teamet en oberoende omimplementation av ett JSON-bibliotek som kan användas i stället för originalet.',
'[1] http://wiki.debian.org/qa.debian.org/jsonevil']),
'libnx-x11-6t64':('libNX_X11-biblioteket för nxagents klientdel',[
'NX är en programvarusvit som ger mycket effektiv komprimering av X11-protokollet. Det ökar prestandan när X-program används över ett nätverk, särskilt ett långsamt sådant.',
'Detta paket tillhandahåller biblioteket libNX_X11, en direkt ersättning för libX11 som används av nxagent.']),
'firefox-esr-l10n-tr':('Turkiskt språkpaket för Firefox ESR',[
'Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern webbteknik.',
'Detta paket innehåller lokaliseringen av Firefox ESR till turkiska.']),
'pdns-backend-mysql':('MySQL/MariaDB-bakände för PowerDNS',[
'PowerDNS är en mångsidig namnserver som stöder många olika bakändar, från enkla zonfiler till relationsdatabaser och algoritmer för lastbalansering och redundansväxling. PowerDNS försöker prioritera hastighet och säkerhet.',
'Detta paket innehåller MySQL/MariaDB-bakänden för namnservern PowerDNS. Den har konfigurerbara SQL-satser.']),
'firefox-esr-l10n-sk':('Slovakiskt språkpaket för Firefox ESR',[
'Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern webbteknik.',
'Detta paket innehåller lokaliseringen av Firefox ESR till slovakiska.']),
}
def formatted(parts):
 result=[]
 for p in parts:
  result.append(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False))
 return '\n .\n'.join(result)
out=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-018.json').read_text()):
 n=r['package']
 if n not in T:continue
 short,parts=T[n]
 row=dict(r,candidate_short=short,candidate_long=formatted(parts),language_checked=True,
  second_pass_checked=True,review_stage='yeager_local',advisory_only=True,
  review_note='Compared source paragraphs, product names and technical identifiers; corrected the Swedish draft.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],row['candidate_long']),(n,structure_issues(row['original_long'],row['candidate_long']))
 assert not issues(row),(n,issues(row))
 out.append(row)
write_json(root/'DDTP-ranked-curated-018.json',out)
print('Curated',len(out))
