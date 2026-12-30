#!/usr/bin/env python3
"""Compare ranked template, editor and desktop utility descriptions."""
import fcntl,json,time,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

def wrap(p):return textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def bullets(lines,marker='*'):
 return '\n'.join(textwrap.fill(p,79,initial_indent='  '+marker+' ',subsequent_indent='    ',
           break_long_words=False,break_on_hyphens=False) for p in lines)
REVIEW={
 'ruby-erubi':('Liten ERB-implementation',
  wrap('Erubi är en ERB-mallmotor för Ruby. Det är en förenklad avgrening av Erubis som använder samma grundläggande algoritm, med följande skillnader:')+'\n .\n'+bullets([
   'Hanterar efterställda villkorsuttryck vid escapning (t.ex. <tt><%= foo if bar %></tt>)',
   'Stöder frozen_string_literal: true i mallar via alternativet :freeze',
   "Fungerar med Rubys --enable-frozen-string-literal",
   'Fryser automatiskt strängar för malltext när Ruby optimerar den (i Ruby 2.1+)',
   "Escapar ' (apostrof) vid escapning för bättre XSS-skydd",
   'Har 6 gånger snabbare escapning i Ruby 2.3+ genom att använda cgi/escape',
   'Har 86% mindre minnesavtryck',
   'Ändrar inte befintliga klasser genom så kallad monkey patching (Erubis lägger till en metod i Kernel)',
   'Använder en oföränderlig design där alla alternativ skickas till konstruktorn, som returnerar ett fryst objekt',
   'Har enklare intern kod (1 fil, <150 kodrader)'])),
 'elpa-gnuplot-mode':('Gnuplot-läge för Emacs',
  wrap('Gnuplot är ett huvudläge för olika Emacs-varianter med följande funktioner:')+'\n'+bullets([
    'Funktioner för att rita linjer, regioner, hela skript eller hela filer',
    'Grafiskt gränssnitt för att ställa in kommandoargument',
    'Syntaxfärgläggning',
    'Komplettering av vanliga ord i Gnuplot',
    'Indrag av kod',
    'Hjälp via Info för Gnuplots funktioner och egenskaper',
    'Interaktion med Gnuplot via comint',
    'Rullgardinsmenyer och ett verktygsfält',
    'Ett snabbreferensblad i PostScript-format ingår'], '-')),
 'kid3-core':('Kärnbibliotek och data för ljudtaggredigeraren Kid3',
  wrap('Med Kid3, en ID3-taggredigerare för KDE, kan du:')+'\n'+bullets([
   'Redigera ID3v1.1-taggar i dina MP3-filer',
   'Redigera alla ID3v2.3- och ID3v2.4-ramar i dina MP3-filer',
   'Konvertera mellan ID3v1.1-, ID3v2.3- och ID3v2.4-taggar',
   'Redigera taggar i MP3-, Ogg/Vorbis-, Opus-, DSF-, FLAC-, MPC-, APE-, MP4/AAC-, MP2-, Speex-, TrueAudio-, WavPack-, WMA-, WAV- och AIFF-filer samt i trackermoduler.',
   'Redigera taggar i flera filer samtidigt. Exempelvis kan artist, album, år och genre ofta ha samma värden i alla filer på ett album',
   'Skapa taggar från filnamn',
   'Skapa taggar från innehållet i taggfält',
   'Skapa filnamn från taggar',
   'Skapa spellistefiler',
   'Automatisk ändring av skiftläge och översättning av strängar',
   'Importera och exportera albumdata',
   'Importera från gnudb.org, MusicBrainz, Discogs, Amazon'])+'\n .\n'+
   wrap('Det här paketet innehåller gemensamma bibliotek och data som används av både kid3 och kid3-qt.')),
 'syncthing-gtk':('GTK3-baserat grafiskt gränssnitt (GUI) och aviseringsikon för syncthing',
  wrap('Ett GTK3-baserat grafiskt gränssnitt (GUI) för Syncthing med stöd för:')+'\n .\n'+bullets([
   'Lägga till, redigera och ta bort noder',
   'Lägga till, redigera och ta bort förråd',
   'Starta om eller stänga av servern',
   'Redigera bakgrundsprocessens inställningar',
   'Snabb inledande konfiguration med en guide'])+'\n .\n'+
   wrap('Det erbjuder också skrivbordsintegration med olika filhanterare (Nautilus, Nemo och Caja) samt med skrivbordsmiljön i form av en programindikator.')),
}
def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  sources={r['package']:r for r in json.loads((s.ROOT/'DDTP-ubuntu-source-review-442.json').read_text())}
  jobs=[]
  for name,(short,long) in REVIEW.items():
   if name in existing:continue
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
    manual_note='Compared source paragraphs, feature lists and identifiers with cached Debian descriptions.',
    compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates',len(jobs),flush=True)
if __name__=='__main__':main()
