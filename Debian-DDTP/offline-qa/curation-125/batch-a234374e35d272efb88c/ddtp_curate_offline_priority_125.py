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
EXPECTED_SOURCE = {'stunnel4': 'fc7b6189e6af88487e27d17d79356dc263ab7f65bc8c43d263ff95f6abb824c6', 'libheif-plugin-dav1d': '2628f58f8f5537f7d34c8bee3afdee4753043a807269695e5526277d06fe31aa', 'libkrb5-dev': 'a6211497d8535009eeb0bdf7f6019b91517373a7cba6a12f14c0a903e192bc84', 'dovecot-managesieved': '8a046949fded75f4048eeb1a36c5180d7c079338e148a844539bfb0986416550', 'calibre': '063a9ff6146a690a28af6345450ea159298471ae59db1f7ccf1bcea927f91496'}  # gitleaks:allow - public source SHA256
TEXT = {'stunnel4': ('universell SSL-tunnel för nätverksdemoner – kompatibilitetspaket', ['Programmet stunnel är avsett att fungera som ett SSL-krypteringslager mellan en fjärrklient och en lokal server (som kan startas av inetd) eller en fjärrserver. Om du har demoner utan SSL-stöd på systemet kan du enkelt konfigurera dem att kommunicera med klienter över en säker SSL-kanal.', 'stunnel kan lägga till SSL-funktioner till vanliga inetd-demoner, såsom POP-2-, POP-3- och IMAP-servrar, utan att programmens kod behöver ändras.', 'Detta paket tillhandahåller den symboliska länken /usr/bin/stunnel4 för kompatibilitet med andra paket. Så snart alla omvända beroenden inom Debian har anpassats till att använda /usr/bin/stunnel kommer det att bli ett rent övergångspaket.']), 'libheif-plugin-dav1d': ('avkodare och kodare för HEIF- och AVIF-filformat – dav1d-insticksmodul', ['libheif är en avkodare och kodare för filformaten HEIF och AVIF (AV1 Image File Format) enligt ISO/IEC 23008-12:2017. Funktionerna i ISO/IEC 23008-12:2022 (andra utgåvan) stöds delvis.', 'HEIF och AVIF är nya bildfilformat som använder HEVC (H.265) respektive AV1 för bildkodning för att uppnå högsta möjliga komprimeringsgrad.', 'libheif stöder olika kodekar som tillhandahålls av insticksmoduler för avkodning och kodning av bilder.', 'Detta paket innehåller dav1d-insticksmodulen som använder dav1d för att avkoda AV1-bilder.', 'dav1d: https://www.videolan.org/projects/dav1d.html']), 'libkrb5-dev': ('huvudfiler och utvecklingsbibliotek för MIT Kerberos', ['Kerberos är ett system för autentisering av användare och tjänster i ett nätverk. Kerberos är en betrodd tredjepartstjänst. Det innebär att det finns en tredje part (Kerberos-servern) som alla enheter i nätverket (användare och tjänster, vanligen kallade "principals") litar på.', 'Detta är MIT:s referensimplementation av Kerberos V5.', 'Detta paket innehåller de symboliska länkar, huvudfiler och utvecklingsbibliotek som behövs för att kompilera och länka program som använder Kerberos-biblioteken.']), 'dovecot-managesieved': ('säker POP3/IMAP-server – ManageSieve-server', ['Dovecot är en e-postserver vars främsta mål är säkerhet och mycket hög tillförlitlighet. Den anstränger sig för att hantera alla feltillstånd och kontrollera att alla data är giltiga, vilket gör att den nästan aldrig kraschar. Den stöder formaten mbox och Maildir samt de egna formaten dbox och mdbox och bör vara ganska snabb, utbyggbar och portabel.', 'Detta paket innehåller Dovecots ManageSieve-server.']), 'calibre': ('kraftfull och lättanvänd e-bokshanterare', ['Calibre är en komplett lösning för digitala bibliotek. Det omfattar bibliotekshantering, formatkonvertering, konvertering av nyhetsflöden till e-böcker, e-boksläsare och redigerare samt synkronisering av e-boksläsare.', 'Calibre är främst ett katalogiseringsprogram för e-böcker. Det hanterar din e-bokssamling och bygger på begreppet logisk bok, alltså en enda databaspost som kan motsvara e-böcker i flera format. Det stöder också konvertering till och från ett dussin olika e-boksformat.', 'Calibre stöder nästan alla e-boksläsare, till exempel Kindle, Kobo och Nook, och blir kompatibelt med fler enheter vid varje uppdatering. Calibre kan överföra dina e-böcker från en enhet till en annan på några sekunder, trådlöst eller med kabel. Det skickar det bästa filformatet för din enhet och konverterar det automatiskt vid behov.', 'Calibre kan automatiskt hämta nyheter från ett antal webbplatser och RSS-flöden, formatera nyheterna till en e-bok och överföra den till en ansluten enhet.', 'Calibre har också en inbyggd e-boksläsare som kan visa alla större e-boksformat.'])}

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
