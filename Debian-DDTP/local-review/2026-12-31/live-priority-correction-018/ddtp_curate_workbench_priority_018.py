#!/usr/bin/env python3
"""Stage source-compared corrections for live workbench descriptions."""
import fcntl,json,textwrap,time
from ddtp_workbench_semantic_stage import ROOT,LOG,EVIDENCE,complete_records,stage,source_held
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import verify_description,validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT={
 'r-cran-hypergeo':('GNU R-paket med den gaussiska hypergeometriska funktionen för komplexa tal',[
  'Paketet r-cran-hypergeo är ett GNU R-paket som tillhandahåller den gaussiska hypergeometriska funktionen för komplexa tal.']),
 'libkseexpr4':('Inbäddningsbar motor för uttrycksutvärdering – delat bibliotek',[
  'SeExpr är ett inbäddningsbart språk för aritmetiska uttryck som ger flexibel konstnärlig kontroll och anpassning när datorgrafik skapas. Exempel på användningsområden är procedurell geometrisyntes, bildsyntes, simuleringsstyrning, folkmängdsanimation och geometrisk deformation.',
  'KSeExpr är en förgrening av SeExpr som främst används för Krita.',
  'Detta paket innehåller det delade kärnbiblioteket.']),
 'libuser':('Bibliotek för administration av användar- och gruppkonton – verktyg',[
  'Biblioteket libuser implementerar ett standardiserat gränssnitt för att manipulera och administrera användar- och gruppkonton. Biblioteket använder insticksbara bakändar för att kommunicera med sina datakällor.',
  'Exempelprogram som bygger på dem som ingår i programpaketet shadow för lösenord medföljer, däribland lchsh, lchfn, lid, lnewusers, lgroupadd, luseradd, lgroupdel, luserdel, lusermod, lgroupmod, lchage och lpasswd.']),
 'libghc-transformers-base-dev':('Lyft beräkningar från botten av en transformatorstack',[
  'Det tillhandahåller en enkel portning av monadLibs BaseM-typklass till transformers.',
  'Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.']),
 'libreoffice-jsuno':('LibreOffice-modul för skript i JavaScript',[
  'LibreOffice är en fullfjädrad kontorssvit som fungerar som en nästintill direkt ersättning för Microsoft(R) Office.',
  'Skriptramverket låter LibreOffice-användare skriva och köra makron på flera språk, däribland LibreOffice Basic, Python, Java, BeanShell och JavaScript. Dessa makron kan sedan tilldelas menyer, verktygsrader, kortkommandon, händelser och inbäddade objekt.',
  'Detta paket innehåller QuickJS-baserat stöd för JS UNO.'])
}

def main():
 staged={r['package'] for r in json.loads(EVIDENCE.read_text())}
 latest={}
 for e in complete_records(LOG):
  if e.get('item') and e.get('package') in TEXT:latest[e['package']]=e['item']
 accepted=[]
 for name,(short,paras) in TEXT.items():
  if name in staged or name not in latest:continue
  old=latest[name]
  if source_held(old):continue
  assert sha(old['original_short'],old['original_long'])==old['source_sha256']
  long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                      break_long_words=False,break_on_hyphens=False) for p in paras)
  row=dict(old,candidate_short=short,candidate_long=long,language_checked=True,
           second_pass_checked=False,live_source_checked=True)
  if structure_issues(row['original_long'],long) or issues(row):
   print(name,'language held',issues(row),flush=True);continue
  validate(row)
  try:
   time.sleep(8)
   desc,published=verify_description(row,delay=8,with_publication=True)
  except (OSError,ValueError,RuntimeError) as exc:
   print(name,'live check deferred',type(exc).__name__,flush=True);continue
  if published:
   print(name,'already has Swedish on DDTP',flush=True);continue
  entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
             item=row,status='compared',manual_note='Assistant compared English and Swedish terminology, meaning and identifiers.',
             compared_at=time.time())
  accepted.append((row,entry))
  print(name,'source verified',desc,flush=True)
 if accepted:
  with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
   fcntl.flock(lock,fcntl.LOCK_EX)
   stage(accepted)
if __name__=='__main__':main()
