#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 393."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-393.json'
SOURCE_HASH='fb23edeebcb9edbff4dc0c95c31cc1e056f7a58f3408ae2e5ae6e8c91bcda1f9'
REVIEW={'libkf6widgetsaddons-dev': ('Utvecklingsfiler för kwidgetsaddons', ['Här tillhandahålls åtgärdsklasser som kan läggas till i verktygsfält eller menyer, ett stort urval komponenter för att välja tecken, teckensnitt, färger, åtgärder, datum och tider eller MIME-typer samt plattformsanpassade dialogrutor för konfigurationssidor, meddelanderutor och lösenordsförfrågningar.', 'Innehåller utvecklingsfiler för kwidgetsaddons.'], 'Compared action classes, widgets and dialogs.'), 'liblingot0': ('Stämmare för musikinstrument – delat bibliotek', ['Lingot är en stämmare för musikinstrument. Den är noggrann, lätt att använda och mycket anpassningsbar. Den utvecklades ursprungligen för att stämma elgitarrer men kan nu användas för att stämma alla instrument.', 'Det finns vanligtvis ingen anledning att välja detta paket uttryckligen.'], 'Compared tuner scope and package note.'), 'libsdl-perl': ('SDL-bindningar för Perl', ['SDL är ett bibliotek som ger program portabel lågnivååtkomst till en bildbuffert, ljudutmatning, mus och tangentbord. Detta Perl-paket innehåller bindningar för åtkomst till SDL-biblioteket.'], 'Compared SDL interfaces.'), 'libmrm4': ('Motif – MRM (Motif Resource Manager), delat bibliotek', ['Motif är branschens standardverktygslåda för grafiska gränssnittskomponenter för *NIX.', 'Detta paket innehåller det delade biblioteket MRM (Motif Resource Manager).'], 'Compared Motif and MRM.'), 'libopencore-amrnb-dev': ('Adaptive Multi Rate-talkodek – utvecklingsfiler', ['Detta bibliotek innehåller en implementation av specifikationen 3GPP TS 26.073 för talkodeken Adaptive Multi Rate (AMR). Implementationen kommer från OpenCORE-ramverket, som ingår i Googles Android-projekt.', 'Detta paket innehåller filerna som behövs för utveckling.'], 'Compared specification and origin.'), 'libuil4': ('Motif – UIL (User Interface Language), delat bibliotek', ['Motif är branschens standardverktygslåda för grafiska gränssnittskomponenter för *NIX.', 'Detta paket innehåller det delade biblioteket UIL (User Interface Language).'], 'Compared Motif and UIL.'), 'mmm-mode': ('Flera huvudlägen för Emacs', ['MMM Mode är ett mindre läge för Emacs som låter flera huvudlägen samexistera i en buffert. Det lämpar sig särskilt väl för redigering av inbäddad kod, såsom Mason-Perl på serversidan eller HTML-utdata i CGI-skript.'], 'Compared minor mode and embedded code.'), 'nvidia-vaapi-driver': ('VA-API-implementation med NVDEC som bakände', ['nvidia-vaapi-driver är en VA-API-implementation (Video Acceleration API) som använder NVDEC som bakände. Denna implementation är särskilt utformad för att användas av Firefox för accelererad avkodning av webbinnehåll.'], 'Compared VA-API, NVDEC and Firefox.'), 'node-has-unicode': ('Försök avgöra om din terminal stöder Unicode', ['Denna modul identifierar faktiskt stöd för UTF-8.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.'], 'Compared UTF-8 detection.'), 'python3-click-package': ('Click-paket (Python 3-gränssnitt)', ['Click är ett förenklat paketformat som installerar i en separat del av filsystemet och lämpar sig för tredjepartsprogram.', 'Detta paket tillhandahåller Python 3-moduler som används av click och som även kan användas direkt.'], 'Compared Click and Python modules.'), 'node-set-blocking': ('Ställ in blockerande stdio och stderr', ['Ställ in blockerande stdio och stderr så att terminalens utmatning inte trunkeras.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.'], 'Compared output blocking.'), 'node-wide-align': ('Textjusteringsfunktion med stöd för breda tecken', ['Textjusteringsfunktion med stöd för breda tecken för användning i konsolen eller med teckensnitt med fast bredd.', 'Detta bibliotek är ett beroende till webpack. Webpack tar kod som är avsedd för node.js och får den att köras i webbläsaren. Node.js har ett eget API som inte är tillgängligt i webbläsare. Webpack exponerar denna kod för program som inte vet att de körs i en webbläsare.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.'], 'Compared webpack and text alignment.')}

def main():
 if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=SOURCE_HASH:
  raise ValueError('Reviewed snapshot changed')
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
  jobs=[]
  for raw in json.loads(SOURCE.read_text()):
   name=raw['package']
   if name not in REVIEW or name in staged:continue
   short,paragraphs,note=REVIEW[name]
   row=draft(dict(raw,status="language_review",local_short=short,local_paragraphs=paragraphs))
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Assistentens direkta källjämförelse. '+note,
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   stage(jobs)
   for _,entry in jobs:append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
