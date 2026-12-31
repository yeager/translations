#!/usr/bin/env python3
"""Correct offline video and desktop descriptions against signed English."""
import json,re,textwrap
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'libqalculate23':('Kraftfull och lättanvänd skrivbordskalkylator – bibliotek',[
  'Qalculate! är litet och lätt att använda men har stor kraft och mångsidighet. Funktionerna omfattar anpassningsbara funktioner, enheter, godtycklig precision, plottning och ett grafiskt gränssnitt med en enradsinmatning för uttryck som tål fel. Det stöder även traditionella knappar som tillval.',
  'Detta paket innehåller det delade bibliotek som alla gränssnitt till Qalculate! använder.'
 ],'Corrected the expression-entry description and interface terminology.'),
 'libsvtav1enc4':('Skalbar videoteknik för AV1 (delat bibliotek libsvtav1enc)',[
  'Scalable Video Technology for AV1 (SVT-AV1 Encoder) är en kärna för ett AV1-kompatibelt kodningsbibliotek. SVT-AV1-kodaren utvecklas med sikte på prestandanivåer för både VOD och direktkodning och transkodning av video. Implementeringen av SVT-AV1-avkodaren är inriktad på framtida forskning om kodekar.',
  'Detta paket tillhandahåller det delade biblioteket libsvtav1enc.'
 ],'Corrected the library identifier and encoder/decoder descriptions.'),
 'libx264-165':('Videokodningsbiblioteket x264',[
  'libx264 är ett avancerat kodningsbibliotek för att skapa H.264-videoströmmar (MPEG-4 AVC).',
  'Detta paket innehåller det delade biblioteket libx264.'
 ],'Preserved the complete H.264 format designation.'),
 'libluajit-5.1-2':('Gren av LuaJIT som underhålls av OpenResty (delade objekt)',[
  'LuaJIT implementerar alla språkfunktioner som definieras av Lua 5.1. Den virtuella maskinen (VM) är API- och ABI-kompatibel med standardtolken för Lua och kan användas som en direkt ersättning.',
  'Detta paket innehåller en inbäddningsbar version av LuaJIT som kan användas som ersättning för det delade standardbiblioteket liblua-5.1.'
 ],'Translated drop-in replacement and clarified ABI compatibility.'),
 'libvpx12':('Videokodekarna VP8 och VP9 (delat bibliotek)',[
  'VP8 och VP9 är öppna videokodekar som ursprungligen utvecklades av On2 och släpptes som öppen källkod av Google Inc. De är efterföljare till kodeken VP3, som Theora-kodeken byggde på.',
  'Detta paket innehåller de delade biblioteken.'
 ],'Translated codec terminology and clarified the VP3 relationship.'),
 'cinnamon':('Nyskapande och bekväm skrivbordsmiljö',[
  'Cinnamon är en skrivbordsmiljö som erbjuder avancerade, nyskapande funktioner och en traditionell användarupplevelse.',
  'Skrivbordets layout liknar GNOME 2. Den underliggande tekniken är en förgrening av gnome-shell. Tonvikten ligger på att användarna ska känna sig hemma och få en lättanvänd och bekväm skrivbordsmiljö.'
 ],'Corrected singular agreement and the technical fork description.')
}

def main():
 db=connect(); changed=[]
 with db:
  for name,(short,paras,note) in REVIEWS.items():
   row=db.execute("SELECT source,candidate,release,item FROM jobs WHERE package=? AND status IN ('model_pending','needs_check','qa_pending','local_compared','assistant_compared') ORDER BY rank LIMIT 1",(name,)).fetchone()
   if not row:continue
   source,old,release,raw=row;r=json.loads(raw)
   assert sha(r['original_short'],r['original_long'])==source
   assert len(re.split(r'\n[ \t]*\.[ \t]*\n',r['original_long'].strip()))==len(paras)
   long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
       break_long_words=False,break_on_hyphens=False) for p in paras)
   r.update(candidate_short=short,candidate_long=long,local_source_comparison_note=note,
            advisory_only=True,language_checked=False,second_pass_checked=False)
   new=candidate_sha(r)
   if new==old or structure_issues(r['original_long'],long):raise ValueError(name)
   flags=triage(r)['issues']
   if flags:raise ValueError((name,flags))
   db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=?",(name,source,old))
   db.execute('INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status) VALUES(?,?,?,?,?,?,?)',
      (name,source,new,r['popcon_rank'],release,json.dumps(r,ensure_ascii=False),'qa_pending'))
   changed.append(dict(package=name,source_sha256=source,previous_candidate_sha256=old,
                       candidate_sha256=new,note=note))
 write_json(ROOT/'DDTP-offline-priority-corrections-017.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
