#!/usr/bin/env python3
"""Compare ranked drafts with the complete English descriptions."""
import json,re,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
T={
'tgt':('Linux-demon och verktyg för SCSI-mål i användarrymden',[
'Linux target-ramverket (tgt) gör att ett Linux-system kan tillhandahålla SCSI-enheter (mål) över nätverksbaserade SCSI-transporter.',
'tgt består av en demon och verktyg i användarrymden med stöd för följande transporter:',
'  - iSCSI (SCSI över IP)\n  - iSER (iSCSI över RDMA med Infiniband)',
'tgt stöder också olika lagringstyper som bakomliggande lagring för logiska SCSI-enheter:',
'  - Vanliga filer och blockenheter\n  - Ceph/RADOS RBD-volymer\n  - GlusterFS-volymer',
'Detta paket innehåller demonen och verktygen för användarrymden.']),
'libkf6textautogeneratetextmcpprotocolcore1':('KDE-tillägg för texthantering – MCP-kärna för textgenerering',[
'KTextAddons är en samling bibliotek med texttillägg som utvecklas av KDE-gemenskapen.',
'Biblioteken erbjuder bland annat automatisk korrigering, uppläsning av text, grammatikkontroll, textöversättning och stöd för uttryckssymboler.',
'Detta paket tillhandahåller kärnan för MCP-protokollet i biblioteket för automatisk textgenerering.']),
'libeclipse-jdt-core-compiler-batch-java':('Eclipse Java-kompilator för satsvis kompilering',[
'Eclipse JDT Core är Java-infrastrukturen i utvecklingsmiljön Eclipse Java. Det omfattar:',
'  * En inkrementell Java-kompilator. Den är implementerad som en byggkomponent i Eclipse och bygger på teknik från VisualAge for Java-kompilatorn. Den gör det bland annat möjligt att köra och felsöka kod som fortfarande innehåller olösta fel.\n  * En Java-modell med ett API för att navigera i trädet av Java-element. Modellen ger en Java-centrerad vy av ett projekt och visar bland annat paketfragment, kompileringsenheter, binärklasser, typer, metoder och fält.\n  * En Java-dokumentmodell med ett API för att bearbeta strukturerade Java-källdokument.\n  * Stöd för kodassistans och kodval.\n  * En indexbaserad sökinfrastruktur för sökning, kodassistans, beräkning av typhierarkier och refaktorering. Javasökmotorn kan hitta exakta träffar i både källkod och binärfiler.\n  * Stöd för evaluering på en arbetsbladssida eller i en felsökningskontext.\n  * Formatering av källkod.',
'Detta paket innehåller samlingen org.eclipse.jdt.core.compiler.batch.']),
'python3-patiencediff':('Diff-implementation med balans mellan prestanda, läsbarhet och enkel kod',[
'Detta paket innehåller en implementation av algoritmen ``patiencediff``, först beskriven av Bram Cohen.',
'Liksom Pythons ``difflib`` erbjuder modulen både funktionen ``unified_diff`` för att skapa diffar av textfiler i enhetligt format och en SequenceMatcher som kan användas på godtyckliga listor.',
'Patiencediff ger en bra balans mellan prestanda, lättlästa resultat och enkel implementation.',
'Detta paket innehåller Python 3-versionen av biblioteket.']),
'cyrus-common':('Cyrus e-postsystem – gemensamma filer',[
'Cyrus är en IMAP-server som är utformad för att hantera mycket stora mängder e-post. Den har flera funktioner som saknas i andra IMAP-implementationer, bland annat stöd för:\n  - körning av demonen utan root-behörighet,\n  - POP3 och NNTP utöver vanlig IMAP,\n  - CalDAV och CardDAV,\n  - säker IMAP med SSL,\n  - filtrering på serversidan med Sieve,\n  - e-postanvändare utan inloggningskonton,\n  - enkla e-postkvoter,\n  - virtuella domäner,\n  - IPv6.',
'Cyrus kan inte läsa e-post från eller lagra den i den vanliga e-postkön. Det lagrar e-post i en separat katalog i ett eget MH-liknande format.',
'Detta paket innehåller de gemensamma filer som övriga Cyrus-komponenter behöver. Paketen cyrus-imapd och/eller cyrus-pop3d behövs för stöd för IMAP respektive POP3. cyrus-murder kan användas för att aktivera proxyfunktioner för IMAP, POP3 och LMTP. cyrus-replication kan användas för att replikera data mellan två IMAP-servrar.']),
'docker-registry':('Docker-verktyg för att paketera, distribuera, lagra och leverera innehåll',[
'Dockers verktyg för att paketera, distribuera, lagra och leverera innehåll.',
'Implementationen av Docker Registry 2.0 i detta paket är avsedd för lagring och distribution av Docker-avbilder. Den ersätter projektet docker/docker-registry med en ny API-utformning inriktad på säkerhet och prestanda.',
'Projektet ska tillhandahålla en implementation av ett V2-API för Dockers kärnprojekt. API:et ska kunna bäddas in och förenkla säker hämtning och överföring av innehåll från Docker-demoner.',
'Den nya registerimplementationen ger följande fördelar:',
'  * snabbare överföring i båda riktningarna\n  * ny, effektivare implementation\n  * enklare driftsättning\n  * utbytbar lagringsbakände\n  * webhook-notiser']),
'pyhoca-cli':('X2Go-klient för kommandoraden, skriven i Python',[
'X2Go är en serverbaserad datormiljö med\n  - återupptagning av sessioner\n  - stöd för låg bandbredd\n  - stöd för sessionsförmedling\n  - stöd för montering av masslagringsenheter på klientsidan\n  - stöd för utskrift på klientsidan\n  - ljudstöd\n  - autentisering med smartkort och USB-minne',
'PyHoca-CLI tillhandahåller en enkel och flexibel kommandoradsklient skriven i Python som låter dig styra X2Go-klientsessioner på skrivbordsdatorer och tunna klienter.'])
}
for name in ('libeclipse-jdt-core-compiler-batch-java',):
 short,parts=T[name]
 T[name]=(short,[parts[0]+'\n'+parts[1],parts[2]])
def formatted(parts):
 out=[]
 for p in parts:
  lines=[]
  for line in p.splitlines():
   m=re.match(r'  ([*+-]) (.*)',line)
   if m:
    lines.append(textwrap.fill(m[2],77,initial_indent='  '+m[1]+' ',subsequent_indent='    ',break_on_hyphens=False))
   else:lines.append(textwrap.fill(line,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False))
  out.append('\n'.join(lines))
 return '\n .\n'.join(out)
rows=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-027.json').read_text()):
 n=r['package']
 if n not in T:continue
 short,paras=T[n];long=formatted(paras)
 row={k:r[k] for k in ('package','popcon_rank','description_md5','description_id','original_short','original_long','source_sha256')}
 row.update(candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
  live_source_checked=True,review_stage='yeager_local',advisory_only=True,
  review_note='Compared source paragraphs, lists, technical names and package functions; corrected Swedish wording.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 rows.append(row)
write_json(root/'DDTP-ranked-curated-027.json',rows)
print('Curated',len(rows))
