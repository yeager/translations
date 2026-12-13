import json,pathlib,sys
sys.path.insert(0,'/home/yeager/Dokument/ChatGPT/l10n/tools/svlang/src')
from svlang.checkers.frequency import SwedishFrequency
from svlang.checkers.naturalness import SwedishNaturalness
from svlang.checkers.svengelska import SvengelskaChecker
from svlang.checkers.skrivregler import SkrivreglerChecker
D=pathlib.Path(__file__).parent;doc=json.loads((D/'maps-reviewed.json').read_text())
freq=SwedishFrequency();natural=SwedishNaturalness();ang=SvengelskaChecker();writing=SkrivreglerChecker()
records=[]
for row in doc['rows']:
 for form,text in row['target_after'].items():
  result=natural.analyze(text)
  records.append({'position':row['position'],'source_id':row['source_id'],'form':form,'text':text,
   'naturalness':result.score,
   'naturalness_issues':[i._asdict() for i in result.issues],
   'rare_words':[{'word':x.word,'frequency_score':x.frequency_score,'rank':x.rank} for x in freq.analyze_text(text,threshold=0.002)],
   'anglicisms':[vars(x) for x in ang.check(text)],
   'writing_issues':[x.__dict__ for x in writing.check(text)]})
out={'tool':'svlang 0.3.4','granularity':'each translated form analyzed separately','rows':records,
 'summary':{'forms':len(records),'naturalness_issues':sum(len(r['naturalness_issues']) for r in records),'rare_word_forms':sum(len(r['rare_words']) for r in records),'anglicism_hits':sum(len(r['anglicisms']) for r in records),'writing_issues':sum(len(r['writing_issues']) for r in records)}}
(D/'svlang-row-qa.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out['summary'],ensure_ascii=False))
for r in records:
 if r['naturalness_issues'] or r['anglicisms'] or r['writing_issues']:
  print(r['position'],r['text'][:140], 'N=',[i['category'] for i in r['naturalness_issues']], 'A=',[i['word'] for i in r['anglicisms']], 'W=',[i['rule'] for i in r['writing_issues']])
