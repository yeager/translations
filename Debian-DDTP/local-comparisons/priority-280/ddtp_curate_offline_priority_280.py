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
EXPECTED_SOURCE = {'schroot': 'b1a76b708fa9be81a0122e46b3c7ab28513c7c483314de86b82dec42b3c40dc6', 'krb5-multidev': 'e8c5ce006679a2c0bc444f8e231653ea9f1bc94e06bdf3aa89451bcc714d7369', 'python3-paramiko': 'd5899b096e364c8fb90cade2ef1071ca7b4a043824ff0c5d9af94a830a193027', 'qemu-user': '8dd3e474f318f7e8aff30ff115983b7de9146ea6e29f93799e45051be0dedf90', 'libwebcam0': '93d97f8eea359a191f4ad289b3fed7527f5895ff66acc13652ec9b0cd06eef99', 'cockpit-bridge': 'bc7054138c26e9b86a34e1b2d6195db88bb76f1c768a1e1e213c47341abe7277', 'libsepol-dev': '529718285ffa1072b22a786a727b18bbff510bbf1f70a4e3e8dec960bf6e2b46', 'libairspy0': '5f963b882cebd1292deee9bc62eb0402e68fd502d5ad8685449861e54418eea5', 'libtext-levenshteinxs-perl': '40ff0406ae927d0f64d3207972e1aa81fc8275a1023519ec118624189b9f5b3d', 'libdevel-size-perl': 'e2e5559f70d7cab981b3e190e8bae86c381424954d6f0f23c287acb2c531abaf'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'schroot': ['Kör kommandon i en chroot-miljö', ['schroot låter användare köra kommandon eller interaktiva skal i olika chroot-miljöer. Ett valfritt antal namngivna chroot-miljöer kan skapas och åtkomstbehörigheter, inklusive rotåtkomst för vanliga användare, kan tilldelas per användare eller grupp. Dessutom kan schroot byta till en annan användare i chroot-miljön med PAM för autentisering och auktorisering. Alla åtgärder loggas av säkerhetsskäl.', 'Flera typer av chroot-miljöer stöds, däribland vanliga kataloger i filsystemet och blockenheter. Även sessioner och beständiga chroot-miljöer som skapas vid behov från filer (tar med valfri komprimering) samt ögonblicksbilder från Btrfs, ZFS och LVM stöds.', 'schroot stöder kärnans personligheter, vilket gör att program som körs i chroot-miljön kan ha en annan personlighet. Det går exempelvis att köra 32-bitars chroot-miljöer på 64-bitarssystem eller till och med köra binärfiler från alternativa operativsystem som SVR4 eller Xenix.', 'schroot integreras också med sbuild för att bygga paket med alla chroot-typer som stöds, däribland sessionshanterade typer som ögonblicksbilder från Btrfs, ZFS och LVM.', 'schroot delar de flesta av sina alternativ med dchroot men erbjuder betydligt fler funktioner.']], 'krb5-multidev': ['Utvecklingsfiler för MIT Kerberos utan konflikt med Heimdal', ['Kerberos är ett system för autentisering av användare och tjänster i ett nätverk. Kerberos är en betrodd tredjepartstjänst. Det innebär att en tredje part (Kerberos-servern) är betrodd av alla entiteter i nätverket, vanligen kallade ”principals” (huvudmän).', 'Detta är MIT:s referensimplementation av Kerberos V5.', 'De flesta som vill bygga program mot MIT Kerberos bör installera libkrb5-dev. Det paketet står dock i konflikt med heimdal-dev. Detta paket installerar bibliotek och headerfiler i /usr/include/mit-krb5 och /usr/lib/mit-krb5 och kan installeras tillsammans med heimdal-multidev, som tillhandahåller motsvarande funktioner för Heimdal.']], 'python3-paramiko': ['Skapa SSH v2-anslutningar (Python 3)', ['”Paramiko” är en kombination av de esperantiska orden för ”paranoid” och ”vän”. Det är en Python-modul som implementerar SSH2-protokollet för säkra (krypterade och autentiserade) anslutningar till fjärrmaskiner. Till skillnad från SSL (även kallat TLS) kräver SSH2 inte hierarkiska certifikat undertecknade av en mäktig central myndighet. SSH2 är kanske mest känt som protokollet som ersatte Telnet och rsh för säker åtkomst till fjärrskal, men protokollet kan också öppna godtyckliga kanaler till fjärrtjänster genom den krypterade tunneln (så fungerar exempelvis SFTP).', 'Detta är Python 3-versionen av paketet.']], 'qemu-user': ['QEMU-emulering i användarläge (statiska binärfiler)', ['QEMU är en snabb processoremulator. Paketet stöder för närvarande bland annat emulering av Alpha, ARM, CRIS, i386, LoongArch, M68k (ColdFire), MicroBlaze, MIPS, PowerPC, RISC-V, S390x, SH4, SPARC, x86-64 och Xtensa. Med dynamisk översättning uppnår det rimlig hastighet samtidigt som det är lätt att porta till nya värdprocessorer.', 'Detta paket innehåller statiskt länkade binärfiler för emulering i användarläge. I användarläge kan QEMU starta Linux-processer som kompilerats för en CPU på en annan CPU.', 'Om paketet qemu-user-binfmt också är installerat registrerar det automatiskt binärformatshanterare från detta qemu-user-paket hos kärnan så att främmande binärfiler kan köras direkt. Utan qemu-user-binfmt går det att registrera vissa binfmt genom att installera symboliska länkar från /usr/share/qemu/binfmt.d/*.conf i /etc/binfmt.d/.']], 'libwebcam0': ['Webbkamerabibliotek', ['Webbkamerabiblioteket libwebcam är utformat för att förenkla utvecklingen av webbkameraprogram, främst på Linux men med möjlighet att porta det till andra plattformar, särskilt Solaris. Det förverkligar en del av det som Video4Linux användarlandsbibliotek var tänkt att vara, en lättanvänd bibliotekslösning som skyddar användarna från många av svårigheterna med att använda V4L2-API:t direkt.']], 'cockpit-bridge': ['Serversideskomponent för Cockpit bridge', ['Cockpits bridge-komponent installeras på serversidan och kör kommandon på systemet för det webbaserade användargränssnittets räkning.']], 'libsepol-dev': ['Bibliotek och utvecklingsfiler för hantering av binära SELinux-policyer', ['libsepol låter program enkelt ändra binära SELinux-policyer. Det innebär att ändra standardvärden för booleska variabler eller läsa policyn för analys.', 'Detta paket innehåller headerfilerna och arkiven som används för att länka in biblioteket i dina program.']], 'libairspy0': ['Liten och effektiv programvarudefinierad radiomottagare (bibliotek)', ['Airspy är en programvarudefinierad radio med öppen källkod som kan ta emot mellan 24 MHz och 1750 MHz. Airspy har en bandbredd på 10 MHz. 12-bitars ADC vid 20 MSPS (80 dB SFDR, 64 dB SNR, 10,4 ENOB). Detta är en höghastighetsenhet för USB som får ström via USB-bussen.', 'Detta paket innehåller det delade biblioteket.']], 'libtext-levenshteinxs-perl': ['XS-implementation av Levenshteins redigeringsavstånd', ['Text::LevenshteinXS implementerar Levenshteins redigeringsavstånd med XS. Det bör vara mycket snabbare än den rena Perl-implementationen.', 'Levenshteins redigeringsavstånd är ett mått på hur nära två strängar ligger varandra. Avståndet är antalet ersättningar, borttagningar eller insättningar (”redigeringar”) som behövs för att omvandla den ena strängen till den andra och vice versa. När avståndet mellan två strängar är 0 är de identiska.']], 'libdevel-size-perl': ['Perl-tillägg för att hitta minnesanvändningen hos Perl-variabler', ['Devel::Size tar reda på de faktiska storlekarna på Perl-variabler i byte. Anropa funktionerna med en referens till variabeln vars storlek du vill ha. Om variabeln är en enkel skalär returneras dess storlek. Om den är en hash eller en array använder du en referens vid anropet.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
