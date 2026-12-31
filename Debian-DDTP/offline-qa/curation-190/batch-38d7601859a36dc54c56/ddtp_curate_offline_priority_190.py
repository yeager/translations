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
EXPECTED_SOURCE = {'kate-data': '9ef94b171148a6c03f83c4b007154b10944341ed6a1e04aeeafcb94ebecbc41f', 'libmd4c-html0': 'bd06b6ec19f0e7b4f3eff1cd71754438086aba31d1b67c5548a7903a472fb569', 'python3-dacite': 'c7b2e93c23984d389e5da6021f007ab113a3b59446828986b905704f1a5541bb', 'libpegex-perl': '490daaf7a4070ad897a422c3b1ae35bef090066b5feec65a58b059b6bea668e2', 'autoconf-archive': '80b9e9c9b36605e311b50f6bd6ee2d5d6744e98c378eb48b9bbe3c7b7de04b0e'}  # gitleaks:allow - public source SHA256
TEXT = {'kate-data': ['gemensamma datafiler för textredigeraren Kate', ['Detta paket innehåller de arkitekturoberoende gemensamma datafiler som behövs för redigeraren Kate.']], 'libmd4c-html0': ['Markdown för C – HTML-renderare', ['MD4C är en Markdown-tolkare för C med följande egenskaper:', 'Kompatibilitet: MD4C strävar efter att följa den senaste versionen av CommonMark-specifikationen. För närvarande följer den CommonMark 0.28 fullt ut.', 'Tillägg: MD4C stöder några vanligt efterfrågade och vedertagna tillägg.', 'Kompakthet: MD4C är implementerad i en källkodsfil och en headerfil.', 'Inbäddning: MD4C är lätt att återanvända i andra projekt. Dess API är mycket enkelt och har faktiskt bara en funktion, md_parse().', 'Pushmodell: MD4C tolkar hela dokumentet och anropar återanropsfunktioner som programmet tillhandahåller för början och slutet av varje block och textspann samt för eventuellt textinnehåll.', 'Portabilitet: MD4C kan byggas och fungerar på Windows och Linux, och det bör vara ganska enkelt att få den att fungera även på de flesta andra system.', 'Kodning: MD4C kan kompileras för att känna igen kontrolltecken enbart i ASCII, UTF-8 och, på Windows, även UTF-16, det som på Windows vanligen bara kallas ”Unicode”. Se mer information nedan.', 'Tillåtande licens: MD4C är tillgänglig under MIT-licensen.', 'Detta paket innehåller den fristående konverteraren från Markdown till HTML.']], 'python3-dacite': ['enkelt skapande av dataklasser från ordböcker', ['Att skicka vanliga ordböcker som databehållare mellan funktioner eller metoder är inte god praxis. Du kan förstås skapa en egen klass, men det är onödigt omfattande om du bara vill sammanföra några fält i ett enda objekt.', 'Lyckligtvis har Python en bra lösning på problemet, dataklasser. Med dekoratorn @dataclass kan du enkelt skapa en ny egen typ med en lista över givna fält på ett deklarativt sätt. Dataklasser stöder typangivelser genom sin konstruktion.', 'Även om du använder dataklasser måste du dock skapa deras instanser på något sätt. Ofta är dina indata en ordbok, till exempel innehållet i en HTTP-förfrågan eller rådata från en databas. Om du vill konvertera dessa ordböcker till dataklasser är dacite till stor hjälp.', 'Detta bibliotek skapades ursprungligen för att förenkla skapandet av typannoterade dataöverföringsobjekt (DTO) som kan passera gränser i programarkitekturen.', 'Det är viktigt att nämna att dacite inte är ett bibliotek för datavalidering. Det finns många utmärkta projekt för datavalidering och det finns ingen anledning att duplicera funktionaliteten i dacite. Om du vill validera dina data först bör du kombinera dacite med ett av dessa valideringsbibliotek.']], 'libpegex-perl': ['Acmeist-ramverk för PEG-tolkare', ['Pegex är ett Acmeist-ramverk för tolkare. Det gör det enkelt att skapa tolkare som fungerar likadant i många programmeringsspråk. Pegex hämtar inspiration från tolkningsmotorn som det postmoderna programmeringsspråket Perl 6 bygger på. Pegex för denna möjlighet till andra moderna språk som har en vanlig motor för reguljära uttryck.', 'Namnet Pegex kombinerar Parsing Expression Grammars (PEG) med reguljära uttryck (regex). Det är också vad Pegex gör.', 'PEG är ett nytt sätt att elegant ange rekursiva nedstigningsgrammatiker. Språket Perl 6 definieras i termer av ett självmodifierande PEG-språk som kallas Perl 6 Rules. Programmerare i de flesta moderna språk känner till reguljära uttryck. Pegex definierar en enkel PEG-syntax där alla terminaler är reguljära uttryck. Det gör Pegex ganska snabbt och kraftfullt.', 'Pegex försöker vara det enklaste sättet att definiera nya eller gamla domänspecifika språk (DSL) som behöver användas i flera programmeringsspråk och miljöer, exempelvis JSON, YAML och Markdown. Det är också bra för att skriva tolkare eller kompilatorer som bara behöver fungera i ett språk.']], 'autoconf-archive': ['Autoconf-makroarkiv', ['Autoconf Macro Archive har som mål att tillhandahålla ett centralt arkiv med användbara och testade Autoconf-makron för programutvecklare världen över. Detta paket innehåller hela innehållet i Autoconf Macro Archive som finns på http://www.gnu.org/software/autoconf-archive/.']]}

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
