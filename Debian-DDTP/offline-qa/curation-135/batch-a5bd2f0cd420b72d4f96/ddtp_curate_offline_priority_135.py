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
EXPECTED_SOURCE = {'libdynaloader-functions-perl': 'bdad88d7eaf0f0a161578fbaad33d4c6e9e47e2b1ebccb2e1655056df27d356f', 'libdbd-mysql-perl': '3e5fcbe622adf99dc178ed7a7fae0cde4d99f2cfd202c3b40d338cf8d994984f', 'quodlibet': '2dec070522890b1bfe5f14644f08c01f413dd24af5047d3ed52f85724973bfb6', 'kaddressbook': '230927be78c56129c8592f022a27c8c1e1a6c45cfd84e8d81fcabe27332acf1f', 'python3-dotenv': '46f95cf7b443a9b25f881645a37186a96a42518203f289532c8d253a9ecac036', 'python3-ydiff': 'fdf9b86e855044ebeeb48e15ac151ccf6634d59df024e34aed27eaa9b6b46d45', 'snap': '9e0bbf6d7ee2c583129a0d9675d513653c5ad07b6c2ccd3225e78208be444df2'}  # gitleaks:allow - public source SHA256
TEXT = {'libdynaloader-functions-perl': ['funktionsbaserat gränssnitt för dynamisk inläsning i Perl', ['DynaLoader::Functions tillhandahåller ett funktionsbaserat gränssnitt för den dynamiska inläsning som används av Perl. Vissa detaljer i den dynamiska inläsningen är starkt plattformsberoende, så för att använda funktionerna korrekt måste programmeraren vara uppmärksam på de möjliga plattformsskillnaderna.']], 'libdbd-mysql-perl': ['Perl 5-databasgränssnitt för MariaDB/MySQL', ['DBD::mysql är drivrutinen för Perl 5:s databasgränssnitt för databasen MariaDB/MySQL. DBD::mysql är med andra ord ett gränssnitt mellan programspråket Perl och det programmerings-API för MySQL som medföljer det objektrelationella databashanteringssystemet MariaDB/MySQL. De flesta funktioner som detta API tillhandahåller stöds. Vissa sällan använda funktioner saknas, främst för att ingen har efterfrågat dem. Funktioner som stöds omfattar dock komprimering av data mellan server och klient, tidsgränser, SSL, stöd för förberedda satser, serveradministration som att skapa och ta bort databaser och starta om servern, automatisk återanslutning, utf8, gissning av bindningstyper, platshållare för bindningskommentarer, automatiska insättnings-ID:n, transaktioner, flera resultatuppsättningar och flertrådning.']], 'quodlibet': ['musikhanterare och spelare för GTK3', ['Quod Libet är ett program för musikhantering. Det tillhandahåller flera olika sätt att visa ditt ljudbibliotek samt stöd för internetradio och ljudflöden. Det har mycket flexibla funktioner för redigering och sökning av metadataetiketter och använder samma gränssnitt som Ex Falso.', 'Format som stöds är bland annat MP3, Ogg Vorbis, FLAC, Musepack (MPC), WavPack och MOD/XM/IT.']], 'kaddressbook': ['adressbok och hanterare för kontaktuppgifter', ['KAddressBook gör det möjligt att hantera kontakter effektivt och bekvämt. Det kan läsa in och spara dina kontakter på många olika platser, däribland det lokala filsystemet, LDAP-servrar och SQL-databaser.']], 'python3-dotenv': ['läs och ställ in värden i .env-filen', ['Läser nyckel/värde-par från filen .env och lägger till dem i miljövariablerna. Det är användbart för att hantera inställningar under utveckling och i produktion enligt principerna på http://12factor.net/ . Det körbara programmet heter python-dotenv.']], 'python3-ydiff': ['färgad, inkrementell differensvisning (Python 3)', ['Ydiff är en Python-modul för att visa färgade, inkrementella skillnader i en Git-, Mercurial- eller Svn-arbetskopia eller från standardindata, med stöd för visning sida vid sida och automatisk användning av sidvisare.']], 'snap': ['lokalisering av gener från DNA-sekvens med dold Markovmodell', ['SNAP är ett allmänt genfinningsprogram som lämpar sig för både eukaryota och prokaryota genom. SNAP är en akronym för Semi-HMM-based Nucleic Acid Parser.']]}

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
