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
EXPECTED_SOURCE = {'guestfs-tools': 'cf3b899098641495342bf94e6fcbfe69e31c5ce93486f068206e8cce29cbe035', 'quilt': '5ecb23a5266111cadef24383afd277584fa7c1975e7e8ca3b80f679ffb4adfba', 'mingw-w64-x86-64-dev': '3291e82845fd51807f601256e0042d0e2e207e9a27f2e8272cf5d74114d17d4a', 'kazam': '990bab06955d082f508d3db2d0d1a4ecd1fcb72f26d8b63654c6a7edc1e208ff', 'node-wcwidth.js': 'c25da1924d2da6aa226f662715462fcf2a79ff00a31958422a60bed42c446854', 'libfl-dev': '39b6683b118ea974125b57f1f9690bc363bf02c712054be58c0ea1d4b4efd185', 'pinentry-qt': 'dae6cc9b751d67d39581a4f52d18660a129c821debbb34750f6d86770b6bb2aa', 'tinc': '86416302a51da0e3dddd0b984936e979bec7fddc5a2ddfb5e40a89a455bdccdc'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'guestfs-tools': ['Verktyg för hantering av gästers diskavbilder', ['Biblioteket libguestfs gör det möjligt att komma åt och ändra gästers diskavbilder.', 'Detta paket innehåller det interaktiva skalet guestfish och olika virtualiseringsverktyg, däribland virt-cat, virt-df, virt-edit, virt-filesystems, virt-inspector, virt-ls, virt-make-fs, virt-rescue, virt-resize, virt-tar och virt-win-reg.']], 'quilt': ['Verktyg för arbete med serier av programfixar', ['Quilt hanterar en serie programfixar genom att hålla reda på de ändringar som var och en gör. De är logiskt ordnade som en stack och kan enkelt tillämpas, återtas och uppdateras genom att man rör sig i stacken (push/pop).', 'Quilt lämpar sig för att hantera ytterligare programfixar som tillämpas på ett paket som man har fått som en tar-arkivfil eller som underhålls i ett annat versionshanteringssystem. Stackorganisationen har visat sig effektiv för mycket stora uppsättningar programfixar (fler än hundra). Det utformades faktiskt av och för utvecklare av Linuxkärnan. Andrew Morton från grenen -mm är ursprunglig författare. Den nuvarande huvudutvecklaren använder det främst för att hantera de hundratals programfixar för kärnan som görs för SUSE-distributionen.', 'Detta paket ger sömlös integrering med Debhelper och gör det enkelt för paketansvariga att lägga till ett quilt-baserat system för hantering av programfixar i sina paket. Paketet ger också visst grundläggande stöd för dem som inte använder Debhelper. Se README.Debian för mer information.']], 'mingw-w64-x86-64-dev': ['Utvecklingsfiler för MinGW-w64 med målplattform Win64', ['MinGW-w64 tillhandahåller en utvecklings- och körmiljö för 32- och 64-bitars Windows-program (x86 och x64) med Windows API och GNU Compiler Collection (gcc).', 'Detta paket innehåller de headerfiler och bibliotek som krävs för att bygga 64-bitarsprogram med MinGW-w64 för Visual C Runtime (MSVCRT).', 'Paketet wine64 kan användas för att testa program byggda med MinGW-w64 utan Windows.']], 'kazam': ['Program för skärminspelning och skärmbilder med fokus på utformning', ['Kazam tillhandahåller ett välutformat och lättanvänt gränssnitt för att spela in skärmen och ta skärmbilder. Det kan spela in skrivbordsvideo och flera ljudströmmar samtidigt, med kontroll över ljudnivåerna och det skärmområde som spelas in.', 'Stöd för kodekarna H264 och VP8 är inbyggt.']], 'node-wcwidth.js': ['wcwidth.js är en JavaScript-portning av C-funktionen wcwidth()', ['wcwidth.js är en enkel JavaScript-portning av wcwidth(), som implementerades i C av Markus Kuhn.', 'wcwidth() och dess strängvariant wcswidth() definieras av IEEE Std 1002.1-2001, även kallad POSIX.1-2001, och returnerar antalet kolumner som används för att visa ett brett tecken respektive en sträng på enheter med fast teckenbredd, såsom terminaler. Markus implementation förutsätter att breda tecken är kodade enligt ISO 10646, vilket nästan stämmer för JavaScript. Nästan, eftersom JavaScript använder UCS-2 och har problem med surrogatpar. wcwidth.js omvandlar surrogatpar till Unicode-kodpunkter för att hantera dem korrekt.', 'Node.js är en händelsebaserad JavaScript-motor för serversidan.']], 'libfl-dev': ['Statiskt bibliotek för flex (en snabb generator för lexikalanalysatorer)', ['Flex är ett verktyg för att generera skannrar, det vill säga program som känner igen lexikala mönster i text. Det läser indatafiler som beskriver en skanner som ska genereras. Beskrivningen består av par av reguljära uttryck och C-kod, så kallade regler. Flex genererar en C-källfil, lex.yy.c, som definierar rutinen yylex(). Filen kompileras och länkas med biblioteket -lfl för att skapa en körbar fil. När den körs analyserar den sina indata efter förekomster av de reguljära uttrycken. Varje gång den hittar en sådan förekomst kör den motsvarande C-kod.', 'Detta paket innehåller det statiska biblioteket för flex.']], 'pinentry-qt': ['Qt-baserad dialogruta för PIN-kod eller lösenfras för GnuPG', ['Detta paket innehåller ett program som låter användaren ange PIN-koder eller lösenfraser. Det är användbart för att ange lösenfraser vid användning av krypteringsprogram såsom GnuPG eller e-postklienter som använder det. Det använder ett öppet protokoll och är därför inte bundet till någon särskild programvara.', 'Programmet i paketet implementerar en dialogruta för PIN-koder med Qt-verktygslådan och passar därför särskilt bra för KDE-användare. Om X Window System inte är aktivt används en alternativ dialogruta i textläge. Det finns systerpaket som implementerar dialogrutor för PIN-koder med andra verktygslådor.']], 'tinc': ['Demon för virtuella privata nätverk', ['tinc är en demon med vilken du kan skapa ett virtuellt privat nätverk (VPN). En demon kan hantera flera anslutningar, så du kan skapa ett helt (måttligt stort) VPN med endast en demon per deltagande dator.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
