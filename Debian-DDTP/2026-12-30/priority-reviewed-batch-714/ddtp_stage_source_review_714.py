#!/usr/bin/env python3
"""Stage two source-compared fixes for rejected local drafts."""
import fcntl
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT = Path(__file__).resolve().parent
TEXT = {
 'libopeniscsiusr': (
  'iSCSI-bibliotek för användarutrymmet',
  ' Open-iSCSI-projektet är en plattforms- och transportoberoende\n implementation av iSCSI enligt RFC3720. Den har höga prestanda.\n .\n Open-iSCSI består av en del för användarutrymmet och en för kärnan.\n .\n Kärndelen av Open-iSCSI är skriven från grunden och licensierad under GPL.\n Den implementerar iSCSI:s dataväg, alltså iSCSI Read och iSCSI Write, och\n består av tre laddningsbara moduler: scsi_transport_iscsi.ko, libiscsi.ko\n och iscsi_tcp.ko.\n .\n Användarutrymmet innehåller hela kontrollplanet, däribland hantering av\n konfiguration, iSCSI Discovery, inloggning och utloggning, anslutningsfel\n samt Nop-In och Nop-Out. I framtiden ingår även texthantering, iSNS, SLP\n och Radius.\n .\n Användardelen av Open-iSCSI består av demonprocessen iscsid och ett\n hanteringsverktyg, iscsiadm.\n .\n Detta paket innehåller iSCSI-biblioteket för användarutrymmet.',
  'Compared the kernel and user-space roles, module names and control-plane functions.'),
 'network-manager-applet': (
  'Nätverkshanteringsramverk (program i meddelandefältet)',
  ' NetworkManager är en nätverkstjänst som hanterar nätverksenheter och\n anslutningar och försöker hålla nätverket anslutet när det är tillgängligt.\n Den hanterar Ethernet, Wi-Fi, mobilt bredband (WWAN) och PPPoE och har\n stöd för flera olika VPN-tjänster.\n .\n Paketet innehåller nm-applet, ett GTK-baserat GUI-program som övervakar\n nätverksstatus och enheter och låter användare starta och stoppa\n anslutningar som NetworkManager hanterar.',
  'Compared the managed connection types and the role of nm-applet.'),
 'liblwp-protocol-https-perl': (
  'HTTPS-drivrutin för LWP::UserAgent',
  ' Modulen LWP::Protocol::https ger stöd för HTTPS-URL:er i LWP. Den är ett\n insticksprogram för LWP:s protokollhantering och används därför inte\n direkt. När modulen är installerad kan LWP nå webbplatser med HTTP över\n SSL/TLS.\n .\n Om värdnamnsverifiering begärs i LWP::UserAgent:s ssl_opts och varken\n SSL_ca_file eller SSL_ca_path är inställd, används som standard den fil\n som ca-certificates tillhandahåller för SSL_ca_file.\n .\n Modulen ingick tidigare i libwww-perl men bröts ut i v6.02 för att\n dess beroenden skulle kunna deklareras korrekt för CPAN. Program som\n behöver HTTPS-stöd kan deklarera ett beroende på LWP::Protocol::https och\n behöver då inte känna till vilka underliggande moduler som ska installeras.',
  'Checked exact Perl identifiers, certificate defaults and the v6.02 split.'),
 'bogofilter': (
  'Snabbt bayesianskt skräppostfilter (metapaket)',
  ' Paketet implementerar ett snabbt bayesianskt skräppostfilter enligt de\n riktlinjer Paul Graham föreslog i sin artikel ”A Plan For Spam”.\n .\n Den här versionen förbättrar Pauls förslag avsevärt genom smartare lexikal\n analys. Framför allt bevaras värdnamn och IP-adresser som kännetecken i\n stället för att delas upp. Olika slags överflödiga uppgifter från\n e-postöverföringsagenter (MTA), exempelvis datum och meddelande-ID:n, tas bort för att inte\n göra ordlistorna onödigt stora.',
  'Compared the lexical features, retained addresses and discarded mail metadata.'),
 'mate-power-manager': (
  'Strömhanteringsverktyg för MATE-skrivbordet',
  ' MATE Power Manager är en sessionsdemon för MATE-skrivbordet som hanterar\n strömrelaterade system- och skrivbordshändelser och utför åtgärder därefter.\n Tanken är att dölja de komplicerade uppgifterna och bara visa de inställningar\n som är viktiga för användaren.\n .\n MATE Power Manager visar och hanterar batteristatus, händelser för\n nätanslutning och skärmens ljusstyrka samt strömsparfunktioner för CPU,\n grafikkort och hårddisk. Det kan också utlösa strömsparläge med tillståndet i RAM,\n viloläge eller avstängning och är integrerat med andra MATE-komponenter.',
  'Compared power events, settings, hardware and suspend/hibernate/shutdown.'),
 'mate-power-manager-common': (
  'Strömhanteringsverktyg för MATE-skrivbordet (gemensamma filer)',
  ' MATE Power Manager är en sessionsdemon för MATE-skrivbordet som hanterar\n strömrelaterade system- och skrivbordshändelser och utför åtgärder därefter.\n Tanken är att dölja de komplicerade uppgifterna och bara visa de inställningar\n som är viktiga för användaren.\n .\n MATE Power Manager visar och hanterar batteristatus, händelser för\n nätanslutning och skärmens ljusstyrka samt strömsparfunktioner för CPU,\n grafikkort och hårddisk. Det kan också utlösa strömsparläge med tillståndet i RAM,\n viloläge eller avstängning och är integrerat med andra MATE-komponenter.\n .\n Detta paket innehåller de arkitekturoberoende filerna.',
  'Checked the common-file distinction against the power manager description.'),
 'libavahi-ui-gtk3-0': (
  'Avahis GTK+-gränssnittsbibliotek för GTK3',
  ' Avahi är ett helt LGPL-licensierat ramverk för tjänsteupptäckt med\n multicast-DNS. Det låter program publicera och upptäcka tjänster och värdar\n i ett lokalt nätverk utan särskild konfiguration. Man kan till exempel\n ansluta till ett nätverk och genast hitta skrivare att skriva ut på, filer\n att titta på och personer att prata med.\n .\n Biblioteket innehåller en GTK+-komponent för att bläddra bland tjänster.',
  'Compared multicast DNS discovery, licensing and the GTK+ browsing widget.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-714.json'
    if batch.exists():
        raise ValueError('Batch already exists')
    records = [json.loads(l) for l in (ROOT/'DDTP-workbench-semantic-results.jsonl').read_text().splitlines()]
    writes = {json.loads(l)['package'] for l in (ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()}
    rows = []
    for name,(short,long,note) in TEXT.items():
        prior = next(r for r in reversed(records) if r['package']==name)
        source = prior['item']
        if (name in writes or prior['status']!='needs_check'
            or sha(source['original_short'],source['original_long'])!=prior['source_sha256']
            or candidate_sha(source)!=prior['candidate_sha256']):
            raise ValueError(name+': source or prior status changed')
        row = dict(source,candidate_short=short,candidate_long=long,
            review_stage='yeager_local',review_note=note,language_checked=True,
            second_pass_checked=False,advisory_only=True)
        row['candidate_long'] = '\n'.join(
            '\n'.join(textwrap.wrap(line.strip(), width=78, initial_indent=' ',
                subsequent_indent=' ', break_long_words=False, break_on_hyphens=False))
            if len(line)>80 else line for line in row['candidate_long'].splitlines())
        validate(row)
        if structure_issues(row['original_long'],row['candidate_long']) or issues(row):
            raise ValueError(name+': local checks failed')
        rows.append(row)
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-714-') as tmp:
        stage = Path(tmp)/batch.name
        write_json(stage,rows)
        subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(stage)],check=True,cwd=ROOT)
        qa = json.loads(stage.with_name(stage.stem+'-alla-granskningar.json').read_text())
        if (qa['batch_sha256']!=hashlib.sha256(stage.read_bytes()).hexdigest()
            or qa['all_five_reports_current']!=len(rows) or qa['lint_errors']):
            raise ValueError('Five-tool QA failed')
        with (ROOT/'.ddtp-independent-evidence.lock').open('a') as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            evidence = ROOT/'DDTP-separate-language-reviews.json'
            reviews = json.loads(evidence.read_text())
            for row in rows:
                reviews = [r for r in reviews if r['package']!=row['package']]
                reviews.append(dict(package=row['package'],source_sha256=row['source_sha256'],
                    candidate_sha256=candidate_sha(row),batch=batch.name,
                    review_method='local_assistant_source_comparison',review_note=row['review_note']))
            write_json(evidence,reviews)
            for path in [p for p in Path(tmp).iterdir() if p!=stage]+[stage]:
                fd,temp = tempfile.mkstemp(dir=ROOT,prefix='.'+path.name+'.')
                os.close(fd)
                shutil.copyfile(path,temp)
                os.replace(temp,ROOT/path.name)
    print('Staged',len(rows),'source-compared corrections')

if __name__ == '__main__':
    main()
