#!/usr/bin/env python3
"""Compare cond-let prose and retain literal Emacs configuration examples."""
import fcntl,json,re,textwrap,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

def main():
 r=json.loads(Path('DDTP-source-review-400.json').read_text())[0]
 assert r['package']=='elpa-cond-let'
 assert s.sha(r['original_short'],r['original_long'])==r['source_sha256']
 source=re.split(r'\n[ \t]*\.[ \t]*\n',r['original_long'])
 assert len(source)==12
 prose={
 0:"Emacs tillhandahåller de bindande villkorsformerna `if-let', `if-let*', `when-let', `when-let*', `and-let*' och `while-let'.",
 1:"Detta paket implementerar de saknade `and-let' och `while-let*' samt de ursprungliga `cond-let', `cond-let*', `and$' och `and>'.",
 2:"Detta paket tillhandahåller dessutom mer enhetliga och förbättrade implementationer av de bindande villkorsformer som Emacs redan tillhandahåller. Enbart inläsning av biblioteket skuggar inte de inbyggda implementationerna. Detta kan valfritt göras i ett enskilt biblioteks sammanhang, enligt beskrivningen nedan.",
 3:"`cond-let' och `cond-let*' tillhandahålls under exakt dessa namn. Namnen på alla andra makron som paketet implementerar börjar med `cond-let--', paketets prefix för privata symboler.",
 4:"Användare av paketet förväntas inte använda dessa otympliga namn. Använd i stället Emacs förkortningsfunktion för att använda alla eller några av dessa makron under deras begreppsmässiga namn. Om du till exempel vill använda alla tillgängliga makron lägger du till detta sist i ett bibliotek.",
 6:"Du kan betrakta dessa filspecifika inställningar som ett slags importsatser. Om du gör detta skuggar paketets implementationer de inbyggda implementationerna. Det påverkar inte andra bibliotek, som fortsätter att använda de inbyggda implementationerna.",
 7:"På grund av begränsningar i förkortningsfunktionen måste detta göras för varje enskilt bibliotek. \"dir-locals.el\" kan inte användas.",
 8:"Om du använder `when$', `and$' och `and>' kanske du vill lägga till detta i din konfiguration:",
 10:"Information om de enskilda makrona finns i deras dokumentationssträngar.",
 11:"Se även https://github.com/tarsius/cond-let/wiki."
 }
 parts=[]
 for i,p in enumerate(source):
  if i in (5,9):
   parts.append(p)
  else:
   parts.append(textwrap.fill(prose[i],79,initial_indent=' ' if i else '',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False))
 row={k:r[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
 row.update(candidate_short='Ytterligare och förbättrade bindande villkorsformer',candidate_long='\n .\n'.join(parts),
            language_checked=True,live_source_checked=True,second_pass_checked=False)
 s.validate(row)
 assert not s.structure_issues(r['original_long'],row['candidate_long'])
 assert not s.triage(row)['issues'],s.triage(row)['issues']
 assert not __import__('ddtp_surface_language').issues(row),__import__('ddtp_surface_language').issues(row)
 entry=dict(package=r['package'],source_sha256=r['source_sha256'],candidate_sha256=candidate_sha(row),item=row,
            status='compared',protocol='local-assistant-source-v1',
            manual_note='Compared macro names and prose; retained literal Emacs local variables and configuration code.',
            compared_at=time.time(),timestamp=time.time())
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  s.stage([(row,entry)]);s.append(entry)
if __name__=='__main__':main()
