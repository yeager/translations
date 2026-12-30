from pathlib import Path
import json,csv,sys
root=Path(sys.argv[1] if len(sys.argv)>1 else 'lobehub-sv')/'locales'
r=Path(__file__).resolve().parent
findings=[
 ('onboarding.json','interests.area.marketing','Marknadsföring & marknadsföring','Two distinct source terms collapse into one.'),
 ('setting.json','workspace.onboarding.step2.scenario.marketing','Marknadsföring & marknadsföring','Same issue in workspace onboarding.'),
 ('setting.json','settingsSearch.tabKeywords.stats','analyser, statistik, statistik','Duplicate search keyword.'),
 ('setting.json','settingsSearch.tabKeywords.trash','papperskorgen, papperskorgen, raderad, återställ, återställ, återställ','Several duplicate search keywords.'),
 ('topic.json','doctor.issue.segment-split','Ett nytt meddelande skickades innan det här ämnet laddades färdigt, så en del av {{count}}-meddelanden bröts av av sig självt - visade sig ur funktion och avbröts från assistentens minne av resten.','Duplicated word and unclear rendering of messages displaying out of order.'),
]
rows=[]
for file,key,expected,reason in findings:
 def get(lang):
  d=json.loads((root/lang/file).read_text())
  def flat(obj, prefix=''):
   if isinstance(obj,dict):
    for k,v in obj.items():yield from flat(v, prefix+'.'+k if prefix else k)
   elif isinstance(obj,str):yield prefix,obj
  return dict(flat(d))[key]
 source=get('en-US');target=get('sv-SE')
 assert target==expected,(file,key,target)
 rows.append([file,key,source,target,reason])
with (r/'review-findings.tsv').open('w',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['file','key','english','swedish','finding']);w.writerows(rows)
print('Verified',len(rows),'findings against PR checkout')
