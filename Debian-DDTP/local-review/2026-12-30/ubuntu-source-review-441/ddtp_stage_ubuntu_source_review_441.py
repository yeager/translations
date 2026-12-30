#!/usr/bin/env python3
"""Compare ranked interpreter, desktop and library descriptions."""
import fcntl,json,time,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

def wrap(p):return textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def paras(*p):return '\n .\n'.join(map(wrap,p))
def bullets(lines,marker='*'):
 out=[]
 for p in lines:
  out.append(textwrap.fill(p,79,initial_indent='  '+marker+' ',subsequent_indent='    ',
                           break_long_words=False,break_on_hyphens=False))
 return '\n'.join(out)
REVIEW={
 'ruby-nio4r':('Ruby-bibliotek med ett väljar-API för övervakning av IO-objekt',
   paras('nio4r (New IO for Ruby) tillhandahåller ett abstrakt, plattformsoberoende och tillståndsbevarande API för I/O-väljare i Ruby. I/O-väljare är centrala för händelseslingor baserade på reaktorer och övervakar flera I/O-objekt för olika slags beredskap, exempelvis om de är redo för läsning eller skrivning.',
    'Det mest likartade API som Ruby erbjuder är Kernel.select. Dess select-API kräver dock att du varje gång skickar in arrayer med alla I/O-objekt du är intresserad av. nio4r erbjuder ett mer objektorienterat API där du kan registrera I/O-objekt hos en väljare och sedan hantera dem när de väljs för olika slags händelser.',
    'nio4r är utformat efter Java:s NIO-API, men förenklat för att vara lätt att använda.',
    'Målen är:')+'\n .\n'+bullets([
     'Tillhandahålla högnivågränssnitt för tillståndsbevarande IO-väljare.',
     'Hålla API:t litet för att maximera både portabilitet och prestanda på många olika operativsystem och virtuella Ruby-maskiner.',
     'Tillhandahålla trådsäkra funktioner för arbete med IO-objekt.'])),
 'pypy3':('Snabb alternativ implementation av Python 3.x – PyPy-tolk',
   wrap('PyPy är en snabb och kompatibel alternativ implementation av språket Python (3.x). Det har flera fördelar och särskilda egenskaper:')+'\n'+bullets([
     'Hastighet – tack vare sin JIT-kompilator (just-in-time) körs Python-program ofta snabbare på PyPy på x86.',
     'Minnesanvändning – stora, minneskrävande Python-program kan använda mindre utrymme än med CPython.',
     'Kompatibilitet – PyPy är mycket kompatibelt med befintlig Python-kod. Det stöder ctypes och kan köra populära Python-bibliotek som twisted och django.',
     'Stackless – PyPy stöder Stackless-läget på de flesta plattformar och ger mikrottrådar för omfattande samtidighet.'])+
     '\n .\n'+wrap('Det här paketet innehåller PyPy-tolken för Python 3.x.')),
 'lxinput':('Konfiguration av tangentbord och mus för LXDE',
   paras('LXInput är ett grafiskt program (GUI) för Lightweight X11 Desktop Environment (LXDE).',
         'Det konfigurerar inställningar för tangentbord och mus:')+'\n .\n'+bullets([
     'Fördröjning och intervall vid teckenupprepning',
     'Aktivera eller inaktivera ljudsignaler vid felaktig tangentbordsinmatning',
     'Växla vänster och höger musknapp',
     'Musacceleration och känslighet'])),
 'libcgif0':('GIF-kodare skriven i C (delat bibliotek)',
   wrap('Snabb och lättviktig GIF-kodare som kan skapa GIF-animationer och bilder. Huvudfunktionerna omfattar:')+'\n'+
   bullets(['Användardefinierad global eller lokal färgpalett med upp till 256 färger (GIF-formatets gräns)',
    'Storleksoptimering för GIF-animationer'])+'\n'+
   '  - alternativ för att göra en pixel transparent om den har samma färg som i föregående\n'
   '    bildruta (transparensoptimering)\n'
   '  - koda endast det rektangulära område som skiljer sig från föregående\n'
   '    bildruta (bredd-/höjdningsoptimering)\n'+bullets([
    'Olika alternativ för GIF-animationer – statisk bild, N upprepningar eller oändliga upprepningar',
    'Användardefinierad fördröjning mellan bildrutor, som kan anges separat för varje bildruta'])),
 'resources':('Övervaka systemresurser',
   paras('Resources låter dig övervaka användningen av systemets resurser och styra körande processer och appar. Det är utformat för att vara lätt att använda och passa in på moderna skrivbord genom att använda GNOME:s libadwaita.',
    'Resources kan övervaka följande komponenter:')+'\n'+bullets([
     'Processor (CPU)','Minne','Grafikprocessor (GPU)','Nätverksgränssnitt','Lagringsenheter','Batterier'])),
}
def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  sources={r['package']:r for r in json.loads((s.ROOT/'DDTP-ubuntu-source-review-441.json').read_text())}
  jobs=[]
  for name,(short,long) in REVIEW.items():
   if name in existing:continue
   long='\n'.join(textwrap.fill(line.strip(),79,initial_indent=line[:len(line)-len(line.lstrip())],
      subsequent_indent='    ',break_long_words=False,break_on_hyphens=False)
      if len(line)>80 else line for line in long.splitlines())
   raw=sources[name]
   row={k:raw[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
   row.update(candidate_short=short,candidate_long=long,language_checked=True,live_source_checked=True,second_pass_checked=False)
   try:validate(row)
   except ValueError as exc:
    print(name,'held',exc,flush=True);continue
   issues=structure_issues(row['original_long'],long)+triage(row)['issues']
   if issues:
    print(name,'held',issues,flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
    item=row,status='compared',protocol='local-assistant-source-v1',
    manual_note='Compared source paragraphs, feature lists and technical terms with cached Debian descriptions.',
    compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates',len(jobs),flush=True)
if __name__=='__main__':main()
