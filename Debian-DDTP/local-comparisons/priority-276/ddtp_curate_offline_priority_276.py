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
EXPECTED_SOURCE = {'libacl1': 'bc1bcc6bcbfe1a8854fd0121a34b907fc79b814730af5c81a42a65119d64c79f', 'libseccomp2': '194543ab85c1661aa2dcf2a06e14902631fec4e74e792cc030c6fb9c91182872', 'libcrypt1': '1e9780bbc618917569a186c5c199f5f28b0c95c3056f79bd21f82b2ade59cd05', 'libre2-11': '1eefecdd08e80123b38fd427c1bfa27a09c3d833955136832e6792bd6b00b275', 'libavcodec63': 'd1cdf08d62edcaee6b64d0384ebf16189046d57c854005c5b9d761f6558e4a9e', 'libavutil61': 'bd0496e061eb02618ae4f2cf3194b252c16ce5bd67d2f8b33e37050063decb27', 'libbluray4': '053295d9cc1bd7120c424bdf41fe5907a33fccffef2f57106e9cb06435de8899', 'libmagickwand-7.q16-10': '52f3419a5eb530454fcfe74ea52716b28c36e44234946e38b263ab917ff1eed6', 'liblouis20': 'a8930bd864d818072cadb7fb67716e131a1b2143f0b4b73770a35113ee653beb', 'libcephfs2': '77ab9b1ad0e370fd8e566f621eeef6277fea491125d9925f7a93612d7413520e', 'python3-ceph-argparse': '67e48c86873050be2369abc319874a5246c4d5801ab23bd182fa5059ad168a7b', 'libcamel-1.2-68': '81bf68f5caf6f84cb5a4a0b5ffef4afc07916673663696db316cbcec3e26e10a', 'libpoppler-cpp3': 'edea6ccd78da3e6ff706d43b32797de0f4b2dc3ed18a5324f9bd2c5f88778a97', 'libedataserver-1.2-28': 'a5be20ed3d3aa253c9558d5dc1411379c2cff19ec517bc974562dfe16a4c0116', 'libebook-contacts-1.2-5': '7eefcbbdebe6555baefaf52bb936ce130e5fdf74a22da44b00c5fc40e5b47ae1', 'libmosquitto1': '736277017c6f35e9d8d3b6b4ccabab61d49b454a4558c33a1af1c8dc31f1c816'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'libacl1': ['Åtkomstkontrollistor – delat bibliotek', ['Detta paket innehåller det delade biblioteket med de 17 funktionerna i POSIX 1003.1e-standardutkastet för hantering av åtkomstkontrollistor.']], 'libseccomp2': ['Högnivågränssnitt till Linux seccomp-filter', ['Detta bibliotek tillhandahåller ett högnivågränssnitt för att konstruera, analysera och installera seccomp-filter via BPF som skickas till Linux-kärnans prctl()-systemanrop.']], 'libcrypt1': ['Delat libcrypt-bibliotek', ['libxcrypt är ett modernt bibliotek för enkelriktad hashning av lösenord. Det stöder DES, MD5, NTHASH, SUNMD5, SHA-2-256, SHA-2-512 och bcrypt-baserade lösenordshashar. Det tillhandahåller de traditionella Unix-gränssnitten crypt och crypt_r samt en uppsättning utökade gränssnitt som crypt_gensalt.']], 'libre2-11': ['Effektivt och principfast bibliotek för reguljära uttryck', ['RE2 är ett snabbt, säkert och trådvänligt alternativ till motorer för reguljära uttryck med bakåtspårning, som de som används i PCRE, Perl och Python. Det är ett C++-bibliotek.', 'RE2 använder automatateori för att garantera att sökningar med reguljära uttryck tar tid som är linjär i indatans storlek. RE2 har minnesgränser så att sökningarna kan begränsas till en fast mängd minne. RE2 är utformat för att använda en liten, fast mängd stackutrymme i C++ oavsett vilka indata eller reguljära uttryck det måste bearbeta. Det är därför användbart i flertrådade miljöer där trådstackarna inte kan växa särskilt mycket.', 'För stora indata är RE2 ofta mycket snabbare än motorer med bakåtspårning. Med hjälp av automatateori kan det göra optimeringar som de andra inte kan göra.']], 'libavcodec63': ['FFmpeg-bibliotek för ljud- och videokodekar – körningsfiler', ['FFmpeg är ett ledande ramverk för multimedia som kan avkoda, koda, transkoda, multiplexera, demultiplexera, strömma, filtrera och spela upp nästan allt som människor och maskiner har skapat. Det stöder allt från de mest obskyra gamla formaten till de allra senaste.', 'Detta bibliotek tillhandahåller ett allmänt ramverk för kodning och avkodning och innehåller flera avkodare och kodare för ljud-, video- och undertextströmmar samt flera bitströmsfilter.', 'Den gemensamma arkitekturen tillhandahåller tjänster från in- och utmatning av bitströmmar till DSP-optimeringar och lämpar sig därför för att implementera robusta och snabba kodekar samt för experiment.', 'Detta paket innehåller körningsfilerna.']], 'libavutil61': ['FFmpeg-hjälpbibliotek för programmering – körningsfiler', ['FFmpeg är ett ledande ramverk för multimedia som kan avkoda, koda, transkoda, multiplexera, demultiplexera, strömma, filtrera och spela upp nästan allt som människor och maskiner har skapat. Det stöder allt från de mest obskyra gamla formaten till de allra senaste.', 'Detta är ett hjälpbibliotek som underlättar portabel multimediaprogrammering. Det innehåller säkra, portabla strängfunktioner, slumptalsgeneratorer, datastrukturer, ytterligare matematiska funktioner, kryptografi och multimedierelaterade funktioner, såsom uppräkningar för bildpunkts- och samplingsformat. Det är inte ett bibliotek för kod som behövs av både libavcodec och libavformat. Målet är att biblioteket ska vara modulärt, litet, effektivt och användbart.', 'Detta paket innehåller körningsfilerna.']], 'libbluray4': ['Bibliotek med stöd för uppspelning av Blu-ray-skivor (delat bibliotek)', ['libbluray är ett bibliotek med öppen källkod för uppspelning av Blu-ray-skivor i mediespelare som VLC och MPlayer. Detta forskningsprojekt utvecklas av ett internationellt team av utvecklare från Doom9. libbluray integrerar navigering, tolkning av spellistor, menyer och BD-J.', 'Observera att de flesta kommersiella Blu-ray-skivor är begränsade av teknikerna AACS eller BD+ och att detta bibliotek inte räcker för att spela upp dem.', 'Detta paket innehåller det delade biblioteket.']], 'libmagickwand-7.q16-10': ['Bibliotek för bildbearbetning – kvantdjup Q16', ['MagickWand-API:t är det rekommenderade gränssnittet mellan programmeringsspråket C och ImageMagicks bildbehandlingsbibliotek. Till skillnad från MagickCore C-API:t använder MagickWand bara ett fåtal opaka typer. Det finns åtkomstfunktioner för att ställa in och hämta viktiga wand-egenskaper.', 'Detta paket innehåller C-biblioteken som behövs för att köra program som använder MagickWand.', 'Denna version av libmagickwand är kompilerad för ett kanaldjup på 16 bitar (Q16).']], 'liblouis20': ['Bibliotek för punktskriftsöversättning – delade bibliotek', ['Liblouis översätter till och från punktskrift. Det stöder datorpunktskrift och litterär punktskrift, översättning med och utan förkortningar för många språk samt avstavning. Liblouis stöder även matematisk punktskrift (Nemeth och Marburg).', 'Detta paket innehåller delade bibliotek.']], 'libcephfs2': ['Klientbibliotek för Ceps distribuerade filsystem', ['Ceph är ett distribuerat nätverksfilsystem som utformats för att ge god prestanda, tillförlitlighet och skalbarhet. Detta är ett delat bibliotek som låter program komma åt ett distribuerat Ceph-filsystem via ett POSIX-liknande gränssnitt.']], 'python3-ceph-argparse': ['Python 3-hjälpbibliotek för Ceps kommandoradsgränssnitt', ['Ceph är ett mycket skalbart, distribuerat lagringssystem med öppen källkod som körs på standardmaskinvara och tillhandahåller objekt-, block- och filsystemslagring.', 'Detta paket innehåller typer och rutiner för Python 3 som används av Ceps kommandoradsgränssnitt och det REST-baserade gränssnittet.']], 'libcamel-1.2-68': ['MIME-bibliotek för meddelandehantering i Evolution', ['Camel är ett allmänt bibliotek för meddelandehantering. Det stöder det standardiserade meddelandesystemet för att ta emot och skicka meddelanden. Det är bakänden för meddelandehantering i Evolution.', 'Evolution är Novell, Inc:s integrerade programpaket för e-post, kalender, uppgifter och adressbok.']], 'libpoppler-cpp3': ['Bibliotek för PDF-rendering (delat C++-bibliotek)', ['Poppler är ett bibliotek för PDF-rendering baserat på PDF-visaren Xpdf.', 'Detta paket tillhandahåller det delade C++-biblioteket för program som använder ett enkelt C++-gränssnitt till Poppler (med STL och inga andra beroenden).']], 'libedataserver-1.2-28': ['Hjälpbibliotek för Evolution-dataservrar', ['Dataservern, kallad ”Evolution Data Server”, ansvarar för kalender- och adressboksinformation.', 'Detta paket är ett hjälpbibliotek för evolution-data-server.']], 'libebook-contacts-1.2-5': ['Klientbibliotek för Evolutions adressböcker', ['Detta paket är ett klientbibliotek för Evolutions adressböcker.', 'Evolution är det integrerade programpaketet från Novell, Inc. för e-post, kalender, uppgifter och adressbok.']], 'libmosquitto1': ['MQTT 5.0/3.1.1/3.1-klientbibliotek', ['Detta är ett C-bibliotek för att implementera MQTT 5.0/3.1.1/3.1-klienter.', 'MQTT tillhandahåller en metod för meddelandehantering med en publicera/prenumerera-modell. Det är resurssnålt både vad gäller bandbredd och hur enkelt det är att implementera. Det är särskilt användbart i nätverkets utkant där en sensor eller annan enkel enhet exempelvis kan implementeras med en Arduino.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending','local_compared') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
