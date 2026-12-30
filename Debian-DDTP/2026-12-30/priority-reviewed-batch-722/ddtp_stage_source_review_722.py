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
 'php-phpseclib': (
  'Implementationer av ett bibliotek för heltalsaritmetik med godtycklig precision',
  ' PHP Secure Communications Library innehåller implementationer av RSA, DES,\n 3DES, RC4, Rijndael, AES, Blowfish, Twofish, SSH-1, SSH-2, SFTP och X.509\n med fullständigt stöd för PKCS#1 (v2.1).',
  'Compared algorithm identifiers and PKCS#1 compliance.'),
 'clevis-tpm2': (
  'Ramverk för automatisk kryptering, TPM2-stöd',
  ' Clevis är ett insticksbart ramverk för automatisk dekryptering. Det kan\n användas för att automatiskt dekryptera data eller låsa upp LUKS-volymer.\n .\n Detta paket tillhandahåller TPM2-modulen.',
  'Compared automated decryption, LUKS and the TPM2 pin.'),
 'lua-luaossl': (
  'OpenSSL-bindningar för Lua',
  ' luaossl är en omfattande uppsättning bindningar till OpenSSL för Lua 5.1\n och senare.\n .\n Det innehåller stöd för hantering av certifikat och nycklar,\n nyckelgenerering, signaturverifiering och omfattande bindningar till\n gränssnitten för särskiljande namn, alternativa namn och X.509v3-tillägg.\n .\n Det tillhandahåller också bindningar till OpenSSL:s gränssnitt för stora\n heltal, meddelandesammandrag, HMAC, chiffer och CSPRNG.',
  'Compared OpenSSL APIs and certificate and cryptographic identifiers.'),
 'libedit-dev': (
  'BSD:s editline- och historikbibliotek (utvecklingsfiler)',
  ' Biblioteket för kommandoradsredigering tillhandahåller allmänna funktioner\n för radredigering, historik och tokenisering.\n .\n Det liknar i viss mån GNU readline.',
  'Compared editing, history, tokenization and readline similarity.'),
 'libpam-passwdqc': (
  'PAM-modul för att tillämpa regler om lösenordsstyrka',
  ' passwdqc är en verktygsuppsättning för kontroll av lösenordsfrasers och\n lösenords styrka och för tillämpning av regler. Den omfattar en PAM-modul\n (libpam-passwdqc), kommandoradsprogrammen pwqcheck och pwqgen samt ett\n bibliotek (libpasswdqc).\n .\n pam_passwdqc kan integreras med PAM så att det anropas när användare byter\n lösenord. Modulen kan kontrollera lösenords och lösenordsfrasers styrka,\n tillämpa regler och erbjuda slumpmässigt skapade lösenordsfraser. Alla dessa\n funktioner är valfria och enkla att konfigurera eller konfigurera om.',
  'Compared PAM integration, optional policy enforcement and exact tool names.'),
 'binutils-gold-x86-64-linux-gnu': (
  'Gold-länkare för ELF-målet x86-64-linux-gnu (föråldrad)',
  ' Gold är tänkt att ha fullständigt stöd för ELF och köras så snabbt som\n möjligt på moderna system. Vid normal användning ersätter det den äldre\n GNU-länkaren utan ändringar.\n .\n VARNING: gold håller på att tas bort från binutils och betraktas som\n föråldrat av utvecklarna.',
  'Compared target triplet, drop-in replacement and deprecation warning.'),
 'lyx-common': (
  'Arkitekturoberoende filer för LyX',
  ' Detta paket innehåller de gemensamma filer för LyX som är\n arkitekturoberoende. Se paketet lyx för en beskrivning av själva LyX.',
  'Compared architecture-independent common files and package reference.'),
 'python3.14-venv': (
  'Interaktivt objektorienterat högnivåspråk (pyvenv-binär, version 3.14)',
  ' Python är ett interaktivt, objektorienterat högnivåspråk. Version 3.14\n innehåller ett omfattande klassbibliotek med många funktioner för\n nätverksprogrammering, systemadministration, ljud och grafik.\n .\n Detta paket innehåller binärfilen pyvenv-3.14.',
  'Compared Python version, class library functions and binary name.'),
 'libocct-foundation-7.9': (
  'OCCT-modul som ligger till grund för alla andra OCCT-klasser',
  ' Open CASCADE Technology är en svit för 3D-ytoch solidmodellering,\n visualisering, datautbyte och snabb programutveckling. Det är en utmärkt\n plattform för utveckling av program för numerisk simulering, bland annat\n CAD/CAM/CAE, AEC och GIS, samt för PDM-program.\n .\n Detta paket innehåller grundklasser som tillhandahåller olika allmänna\n tjänster, såsom automatisk hantering av heapminne, undantagshantering,\n klasser för att bearbeta dataaggregat och grundläggande matematikverktyg.\n .\n Detta paket innehåller följande delade bibliotek:\n   TKernel TKMath',
  'Compared modeling domains, foundation services and exact library names.'),
 'liblog-tracemessages-perl': (
  'Perl-modul för spårningsmeddelanden i Perl-kod',
  ' Detta är Perl-modulen Log::TraceMessages från CPAN.\n .\n Modulen är ett bättre sätt att lägga in spårningsmeddelanden som ”hello\n there” i koden. Den låter dig slå på och av spårning utan att kommentera\n bort spårningssatser. Den erbjuder också bland annat HTML-formaterade\n spårningsmeddelanden för CGI-skript och ett enkelt sätt att spåra\n datastrukturer med Data::Dumper.',
  'Compared tracing controls, CGI formatting and Data::Dumper.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-722.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-722-') as tmp:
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
