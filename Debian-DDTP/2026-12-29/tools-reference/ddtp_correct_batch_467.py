#!/usr/bin/env python3
"""Replace held batch-467 revisions after assistant source comparison."""
import fcntl
import json
import time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import draft, stage
from ddtp_send_parallel import digest

ROOT=Path(__file__).resolve().parent
BATCH='DDTP-archive-yeager-reviewed-467.json'
FIXES={
'python3-stone':('officiellt språk för API-specifikationer (IDL) för Dropbox',[
'Detta är Dropbox officiella språk för API-specifikationer. Definiera ett API en gång i Stone. Använd bakändar, det vill säga kodgeneratorer, för att översätta specifikationen till objekt och funktioner i valfria programmeringsspråk.',
'Detta paket innehåller Python 3-versionen av biblioteket.']),
'libcodemodel-java':('Java-bibliotek för kodgeneratorer',[
'CodeModel är ett Java-bibliotek för kodgeneratorer. Det gör det enklare att generera Java-program än att använda PrintStream.println(). Projektet har sitt ursprung i JAXB Reference Implementation och dess schemakompilator för att generera Java-källfiler.']),
'caja-share':('tillägg för fildelning i Caja',[
'Caja är den officiella filhanteraren för skrivbordsmiljön MATE. Detta paket utökar funktionaliteten i filhanteraren Caja.',
'Cajas delningstillägg låter dig snabbt dela en mapp från filhanteraren utan root-behörighet. Det använder Samba, så att mapparna kan nås från valfritt operativsystem.']),
'libnss-cache':('NSS-modul för filer skapade av nsscache',[
'Detta paket tillhandahåller en Name Service Switch-modul som använder .cache-filer som namntjänst. Den tillhandahåller information om användarkonton, grupp-ID:n, nätgrupper och automatiska monteringar.']),
'util-linux-locales':('lokaliseringsfiler för util-linux',[
'Detta paket innehåller internationaliseringsfilerna för paketet util-linux.',
'De behövs om du vill att programmen i util-linux ska visa sina meddelanden på andra språk än engelska eller om du vill läsa manualsidor på ett annat språk än engelska.']),
'libarchive-extract-perl':('generell modul för att extrahera arkiv',[
'Archive::Extract är en generell mekanism för att extrahera arkiv.',
'Den låter dig extrahera arkiv av typerna .tar, .tar.gz, .gz, .Z, tar.bz2, .tbz, .bz2, .zip, .xz, .txz, .tar.xz eller .lzma utan att behöva tänka på hur det går till eller använda olika gränssnitt för varje typ. Den använder antingen Perl-moduler eller kommandoradsverktyg i systemet.']),
'libdtd-parser-java':('SAX-liknande API för tolkning av XML-DTD:er',[
'Ett SAX-liknande API för att tolka strömmar med XML Document Type Definition (DTD) och generera lämpliga händelser utifrån dem.']),
'libglfw3-dev':('portabelt bibliotek för OpenGL, fönster och inmatning (utvecklingsfiler)',[
'GLFW är ett plattformsoberoende bibliotek med öppen källkod för att skapa fönster med OpenGL-kontexter och hantera inmatning och händelser. Det är enkelt att integrera i befintliga program och tar inte över programmets huvudslinga.',
'Detta paket tillhandahåller utvecklingsfiler.']),
'libpam-u2f':('PAM-modul för Universal 2nd Factor (U2F)',[
'Universal 2nd Factor (U2F) är en autentiseringsmekanism som stärker andra autentiseringsmetoder. Med denna PAM-modul kan en U2F-enhet krävas för autentisering.',
'Paketet innehåller PAM-modulen som utför U2F-autentiseringen. Först måste du utföra U2F-registreringen, vilket kan göras med paketet pamu2fcfg.']),
'r-cran-uuid':('verktyg för att generera och hantera UUID:er',[
'Ett GNU R-bibliotek med verktyg för att generera och hantera UUID:er (universally unique identifiers). Både tidsbaserade och helt slumpmässiga UUID:er stöds.']),
'mesa-common-dev':('utvecklardokumentation för Mesa',[
'Detta paket innehåller specifikationerna för de Mesa-specifika OpenGL-tilläggen, samtliga versionsanteckningar och de huvudfiler för utveckling som är gemensamma för alla Mesa-paket.']),
'libarcus5':('meddelandekö för Cura baserad på protobuf (delat bibliotek)',[
'Detta bibliotek innehåller C++-kod och Python 3-bindningar för att skapa en socket i en tråd och använda den för att skicka och ta emot meddelanden baserade på biblioteket Protocol Buffers. Det är avsett att underlätta kommunikationen mellan Cura och dess bakände samt liknande kod. Detta paket innehåller det dynamiska biblioteket.']),
'libcarp-always-perl':('Perl-modul för utförliga warn- och die-meddelanden med stackspårning',[
'Carp::Always är ett hjälpmedel vid felsökning. Det kan få ett skript att ge utförliga meddelanden med stackspårning när warn() eller die() anropas. Det används därför ofta på kommandoraden för att ge mer sammanhang åt svårförklarliga varningar långt ned i en modul utan att koden behöver ändras.']),
'firefox-esr-l10n-nn-no':('språkpaket för norska (nynorska, Norge) för Firefox ESR',[
'Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
'Detta paket innehåller lokaliseringen av Firefox ESR till norska (nynorska, Norge).']),
'ruby-ipaddress':('Ruby-bibliotek för att hantera IPv4- och IPv6-adresser',[
'IPAddress är ett Ruby-bibliotek som gör det enkelt att på ett kraftfullt sätt hantera IPv4- och IPv6-adresser. Det upprätthåller ett kompatibilitetslager för Rubys eget IPAddr och löser samtidigt många av dess problem.']),
'libreoffice-grammalecte':('fransk stavnings- och grammatikkontroll för LibreOffice',[
'LibreOffice är en fullständig kontorssvit som i stort sett kan ersätta Microsoft(R) Office direkt.',
'Detta paket innehåller libreoffice-grammalecte, ett tillägg för fransk stavningskontroll, grammatikkontroll och avstavning i LibreOffice.']),

'fonts-noto':('metapaket för alla Noto-teckensnitt',[
'Noto är en samling teckensnittsfamiljer som är visuellt samordnade över olika skriftsystem.',
'Använd detta paket om du vill ha alla Noto-teckensnitt.',
'Namnet ”Noto” är en förkortning av ”No Tofu” och syftar på målet att täcka alla levande Unicode-skriftsystem (för närvarande täcks 103, åtminstone delvis).',
'Tofu är japansk jargong för Unicodes ersättningstecken ”�” (U+FFFD), som ofta visas i stället för otilldelade eller okända tecken.']),
'libfastinfoset-java':('Java-bibliotek som implementerar standarden Fast Infoset',[
'Fast Infoset anger en standardiserad binär kodning för XML Information Set. Ett XML-infoset, till exempel ett DOM-träd eller StAX- eller SAX-händelser i programmatisk representation, kan serialiseras till ett XML 1.x-dokument eller till ett Fast Infoset-dokument enligt standarden.',
'Fast Infoset-dokument är i allmänhet mindre och går snabbare att tolka och serialisera än motsvarande XML-dokument.']),


'libmarc-record-perl':('Perl-tillägg för hantering av MARC-poster',[
'Modulserien MARC::* ger en enkel objektorienterad abstraktion för hantering av MARC-poster. Filerna är följande.',
'MARC::Doc::Tutorial\nEn handledning som förklarar hur MARC::Record används.',
'MARC::Record\nKärnklassen för att representera en enskild MARC-post.',
'MARC::Field\nEn annan kärnklass för att representera ett enskilt fält i en post.',
'MARC::Batch\nGrundobjektet för åtkomst till en samling med en eller flera MARC-poster.',
'MARC::File\nBasklassen för MARC-filen.',
'MARC::File::USMARC\nMARC::File::MicroLIF\nUnderklasser till MARC::File för formaten USMARC och MicroLIF.',
'MARC::Lint\nEtt tillägg för att kontrollera att MARC-poster är giltiga.']),
}

def main():
    with (ROOT/'.ddtp-manual-batch-stage.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        old={r['package']:r for r in json.loads((ROOT/BATCH).read_text())}
        receipts={r['package']:r for r in map(json.loads,(ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines())}
        manifest_path=ROOT/'DDTP-archive-replacements.json'
        manifest=json.loads(manifest_path.read_text())
        accepted=[]
        for name,(short,paras) in FIXES.items():
            prior=old[name]
            old_hash=candidate_sha(prior)
            if manifest.get(name,{}).get('old_candidate_sha256')==old_hash:
                continue
            if receipts.get(name,{}).get('candidate_sha256')==old_hash:
                print(name,'already submitted; correction needs live reconciliation',flush=True)
                continue
            row={k:prior[k] for k in ('package','popcon_rank','description_id','description_md5',
                 'source_sha256','original_short','original_long')}
            assert digest(row['original_short'],row['original_long'])==row['source_sha256']
            row.update(status='language_review',live_source_checked=True,local_short=short,local_paragraphs=paras)
            item=draft(row)
            if not item:
                print(name,'structural gate deferred',flush=True)
                continue
            if name=='libmarc-record-perl':
                import textwrap
                item['candidate_long']='\n .\n'.join(
                    '\n'.join(textwrap.fill(line,79,initial_indent=' ',subsequent_indent=' ',
                                             break_long_words=False,break_on_hyphens=False)
                               for line in para.split('\n')) for para in paras)
                from ddtp_send_parallel import validate
                from ddtp_advisory_triage import triage
                from ddtp_structure_gate import structure_issues
                validate(item)
                if triage(item)['issues'] or structure_issues(item['original_long'],item['candidate_long']):
                    print(name,'structured gate deferred',flush=True)
                    continue
            from ddtp_surface_language import issues
            if issues(item):
                print(name,'surface gate deferred',issues(item),flush=True)
                continue
            new_hash=candidate_sha(item)
            assert new_hash!=old_hash
            note='Assistant compared the English source and corrected Swedish terminology, grammar and identifiers.'
            flag(name,'manual_hold','Incorrect Swedish in batch 467; superseded by source-compared revision.',row['source_sha256'],old_hash)
            manifest[name]=dict(old_batch=BATCH,old_candidate_sha256=old_hash,source_sha256=row['source_sha256'],
                                new_candidate_sha256=new_hash,note=note)
            entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=new_hash,
                       status='compared',protocol='assistant-source-comparison-v1',item=item,
                       origin=BATCH,manual_note=note,compared_at=time.time())
            accepted.append((item,entry))
        write_json(manifest_path,manifest)
        if accepted:stage(accepted)
        print('Corrected revisions prepared',len(accepted),flush=True)

if __name__=='__main__':main()
