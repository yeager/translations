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
EXPECTED_SOURCE = {'sops': '4913efc8accc2bf662be2d86a373336d2a573736f75e18826500648bbaef2140', 'pcp-zeroconf': '6bf1043185e08b476ac9e2ecebb102aef75e1e6fc0cf234c9ea7fa23bbf20da8', 'ucarp': 'a1eb2e30458992d1df0fe79f50ded16e5d89dc40e51361c215801fddc035137b', 'yosys-abc': '49f9c3bd0aba52ffa4b37d5ccb4a2cf24a21545905c896d05a5a87611f54c668', 'bankstown-lv2': '7c54e2ae05a034438234d69d043fb51594ec907fae5e4b71f1bc290524c07285', 'claws-mail-managesieve': '017e8fc0fe2a7c23202f9218b6083f6038dcd2163dbe03903e77602169380af4', 'systemtap': '9c2349cb394f9656bdcea099297b064cfaafa7b50cd619c632ffae1d106efb33', 'libghc-semigroupoids-dev': '49123efcae8023acbd82443828225bc4414442bfea4226ecced5970df467a5a0'}  # gitleaks:allow - public source SHA256
TEXT = {'sops': ['Redigerare för krypterade filer', ['SOPS (Secrets OPerationS) är en redigerare för krypterade filer som stöder formaten YAML, JSON, ENV, INI och binärformat. Endast värdena krypteras, så nycklarna förblir läsbara. Det gör att skillnader i krypterade filer kan visas och granskas i versionshanteringen.', 'Datanycklar kan skyddas med age, OpenPGP, AWS KMS, GCP KMS, Azure Key Vault, HashiCorp Vault och HuaweiCloud KMS. Flera huvudnycklar kan kombineras, bland annat genom Shamirs hemlighetsdelning mellan nyckelgrupper.']], 'pcp-zeroconf': ['Zeroconf-paket för Performance Co-Pilot (PCP)', ['Innehåller konfigurationsjusteringar och filer som ökar frekvensen för insamling av mätvärden, flera utökade pmlogger-konfigurationer samt automatiserad pmie-diagnostik, larm och självläkning för den lokala värden.']], 'ucarp': ['Ersättning i användarrymden för automatisk IP-växling med VRRP', ['UCARP låter ett par värdar dela virtuella IP-adresser för att möjliggöra automatisk växling vid fel. Det är en portabel implementation i användarrymden av det säkra och patentfria protokollet Common Address Redundancy Protocol (CARP, OpenBSD:s alternativ till VRRP).', 'CARP-protokollets fördelar är mycket låg belastning, kryptografiskt signerade meddelanden, samverkan mellan olika operativsystem och att ingen extra särskild nätverkslänk mellan de redundanta värdarna behövs.']], 'yosys-abc': ['Algoritmer för syntes och verifiering av sekventiell logik', ['ABC är ett system för syntes och verifiering av binära sekventiella logikkretsar i synkrona hårdvarudesigner. Det kombinerar skalbar logikoptimering baserad på AND-inverteringsgrafer (AIG), DAG-baserad teknikmappning med optimal fördröjning för uppslagstabeller och standardceller samt nyskapande algoritmer för sekventiell syntes och verifiering.', 'Detta är en förgrening av berkeley-abc som underhålls av YosysHQ-teamet för användning i yosys-ramverket för RTL-syntes.']], 'bankstown-lv2': ['Enkelt och snabbt LV2-insticksprogram för basförstärkning', ['Högtalare i små enheter har svårt att återge bas och subbas korrekt. Det beror på begränsningar i effekt och utrymme som gör att de inte kan flytta den mängd luft som krävs för att återge så låga frekvenser vid hörbara ljudnivåer. Konstruktörer av moderna enheter kringgår problemet genom att utnyttja att människans hörsel är lätt att lura. Vi skapar övertoner till bas- och subbasfrekvenser för att få hjärnan att uppfatta mer bas än vad som faktiskt finns.', 'Detta paket innehåller ett LV2-insticksprogram som implementerar en hygglig trestegs psykoakustisk basapproximation.']], 'claws-mail-managesieve': ['Hantera Sieve-filter med Claws Mail', ['Detta insticksprogram för e-postprogrammet Claws Mail tillhandahåller ett gränssnitt för att hantera filtreringsskript på servrar som stöder Sieve.', 'Det gör det möjligt att skapa nya serverskript samt redigera och ta bort befintliga. Det går också att kontrollera syntaxen, men då krävs kunskap om filtreringsspråket.']], 'systemtap': ['Instrumenteringssystem för Linux', ['SystemTap tillhandahåller infrastruktur som förenklar insamlingen av information om ett Linux-system som körs. Det underlättar diagnostik av prestanda- eller funktionsproblem. SystemTap gör att utvecklaren slipper den omständliga och störande följden av instrumentering, omkompilering, installation och omstart som annars kan krävas för att samla in data.', 'SystemTap tillhandahåller ett enkelt kommandoradsgränssnitt och ett skriptspråk för att skriva instrumentering för ett system som körs.']], 'libghc-semigroupoids-dev': ['Haskell 98-semigroupoider – kategori utan identitet', ['En semigroupoid är en kategori utan kravet på identitetspilar för varje objekt i kategorin.', 'När man arbetar med komonader har man ofta <*>-delen av en Applicative, men inte pure. Detta fångades av Uustalu och Vene i ”Essence of Dataflow Programming” i form av klassen ComonadZip innan Applicative fanns. Apply ger en svagare invariant, men för de komonader som används för dataflödesprogrammering (i paketet streams) bevaras denna invariant. Sammansättning av applicativa funktioner bildar en semigroupoid.', 'Detta paket tillhandahåller ett bibliotek för programspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']]}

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
