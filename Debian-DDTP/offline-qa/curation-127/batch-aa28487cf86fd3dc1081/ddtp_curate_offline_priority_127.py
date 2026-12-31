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
EXPECTED_SOURCE = {'biometryd-bin': 'b47ffc72ea583010ac5912b825869e9ed41f36123ce30c956e9bd500fe98a992', 'libghc-transformers-base-dev': 'a0eff158f18116800930b98d9e78ddda6bde5a3f589023be4bb1906ca3fe25a2', 'libxcb-ewmh-dev': 'a9c3d4fcea3eda7a45ae3d860e9bcb5dd44b1f34b98898b3c437a6338dc99be1', 'libghc-contravariant-dev': '346f2fbc842fa7de57d8404ec4bb18e0ed076cc87f692f19e2815aea3f00307a', 'povray': 'c36b9482b4c81958922188b10969f94d874651a692d66f271e6b028d6429483b', 'libcalendar-ocaml-dev': '520f4930b16d94674d42d0b549e7fbaf8e5f5828df6feaf565a9e5a553fc115e', 'libcalendar-ocaml': '7601575114ca739c27873eae99bddf526de0ddac804479bfd98b0b500b8597ce', 'libfastdoubleparser-java': '6f6fc70ed3a7eeb86023298b6011e744a3aad373abbc6ff9293e7e2bb684ec6b', 'firefox-esr-l10n-en-ca': 'eab0d92e7b80fa27a734c51d1bf2cb6aa05cb632eaf6d5f3a5bfc3634b87ce5a', 'libastro1': '44f2ca1ae08e341f575e309317a3a46e4e3f9aa8367b3d11f5eeb75ce9803c53', 'libftdi1-dev': '3e41adcee71806d0a18f2193b8cbed20f839e8024068fdc94499142812341d50', 'libopenxr-loader1': '359b6d21b6981514fcf9cab616fc645580c82d72d8b1d63af7e64bcb1c4edfbb'}  # gitleaks:allow - public source SHA256
TEXT = {'biometryd-bin': ('biometryd – demon- och hjälpbinärer för biometriska enheter', ['biometryd förmedlar och multiplexar åtkomst till biometriska enheter som finns i systemet och gör dem tillgängliga för program och systemkomponenter för identifiering och verifiering av användare.', 'Demon- och hjälpbinärer för användning av tjänster.']), 'libghc-transformers-base-dev': ('lyft beräkningar från nedersta nivån i en transformatorstack', ['Detta är en okomplicerad portering av monadLibs typklass BaseM till transformers.', 'Detta paket tillhandahåller ett bibliotek för programspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']), 'libxcb-ewmh-dev': ('verktygsbibliotek för X C Binding – utvecklingsfiler för EWMH', ['Detta paket innehåller huvud- och biblioteksfiler som behövs för att bygga program med libxcb-ewmh, som tillhandahåller hjälpfunktioner för klienter och fönsterhanterare för EWMH.', 'Modulen xcb-util tillhandahåller ett antal bibliotek som bygger på libxcb, kärnan i X-protokollet, och några av dess tillägg. Dessa experimentella bibliotek tillhandahåller praktiska funktioner och gränssnitt som gör det råa X-protokollet mer användbart. Vissa bibliotek tillhandahåller också klientkod som inte strikt ingår i X-protokollet men som traditionellt har tillhandahållits av Xlib.']), 'libghc-contravariant-dev': ('kontravarianta funktorer', ['Dessa paket tillhandahåller en typklass för kontravarianta funktorer, alltså sådana med metoden contramap :: (a -> b) -> f b -> f a.', 'Detta paket tillhandahåller ett bibliotek för programspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']), 'povray': ('Persistence of Vision-strålspårare (3D-renderare)', ['POV-Ray är en fullfjädrad strålspårare. Strålspårare simulerar objekt och ljuskällor i verkligheten för att beräkna fotorealistiska datorgenererade bilder. På grund av strålspårningens natur kräver processen mycket processorkraft, men ger mer realistiska bilder än renderingstekniker i realtid. I POV-Ray kan du till exempel modellera ett glasprisma och se ett spektrum i den resulterande bilden.', 'POV-Ray är i sig ett kommandoradsverktyg som tar emot scenbeskrivningar skrivna på ett särskilt lättbegripligt språk för att framställa strålspårade bilder eller till och med bildsekvenser för animationer. Du kan skriva scenbeskrivningarna för hand eller använda externa verktyg för att generera hela eller delar av scenen.', 'Paketet povray-includes rekommenderas starkt som tillägg till detta paket.']), 'libcalendar-ocaml-dev': ('OCaml-bibliotek för datum- och tidsoperationer (utvecklingsfiler)', ['OCaml-bibliotek som implementerar vanliga datum- och tidsoperationer med stöd för tidszoner och formaterad utskrift.']), 'libcalendar-ocaml': ('OCaml-bibliotek för datum- och tidsoperationer (körmiljö)', ['OCaml-bibliotek som implementerar vanliga datum- och tidsoperationer med stöd för tidszoner och formaterad utskrift.', 'Detta paket innehåller de delade körbiblioteken.']), 'libfastdoubleparser-java': ('tolkar för double-, float-, BigDecimal- och BigInteger-värden', ['Detta är en Java-portering av Daniel Lemires projekt fast_float.', 'Projektet tillhandahåller tolkar för värden av typerna double, float, BigDecimal och BigInteger. Tolkarna för double och float har optimerats för hastighet för de vanligaste indata. Tolkarna för BigDecimal och BigInteger har optimerats för hastighet för alla indata.', 'Koden i projektet innehåller optimerade versioner för större Java-versioner, som ges ut i en enda flerutgåve-JAR med koden för alla dessa versioner.', 'Detta paket innehåller Java-biblioteket.']), 'firefox-esr-l10n-en-ca': ('språkpaket för Firefox ESR – engelska (Kanada)', ['Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern webbteknik.', 'Detta paket innehåller lokaliseringen av Firefox ESR till engelska (Kanada).']), 'libastro1': ('astronomibibliotek för Marble', ['Marble är en virtuell jordglob och världsatlas med kartverktyg som du kan använda för att lära dig mer om jorden och andra planeter. En liten uppsättning geografiska data ingår så att det kan användas utan internetanslutning.', 'Detta paket innehåller delade bibliotek för astronomistöd i Marble.', 'Detta paket ingår i KDE:s utbildningsmodul.']), 'libftdi1-dev': ('utvecklingsfiler för libftdi1', ['Detta bibliotek kan kommunicera med USB-kretsar av typerna FT232BM, FT245BM, FT2232C, FT2232D, FT245R, FT232H och FT230X från användarrymden. Det använder libusb 1.0 för att kommunicera med kretsarna.', 'Detta paket innehåller huvudfiler och det statiska bibliotek som behövs för att kompilera program som använder libftdi1.']), 'libopenxr-loader1': ('OpenXR-laddare', ['OpenXR är en API-specifikation för att skriva portabel programvara för virtuell verklighet (VR) och förstärkt verklighet som fungerar över plattformsgränser.', 'Detta paket innehåller OpenXR-laddaren, som används av OpenXR-baserad programvara för att komma åt den aktiva körmiljön och hantera API-lager.', 'För att köra OpenXR-baserad programvara behövs en OpenXR-körmiljö utöver detta paket.'])}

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
