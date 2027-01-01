import json,subprocess,re,polib
from pathlib import Path
p=Path(__file__).parent
head='d6fccb774daa87639845c0456355310982f84005'
def read(lang):
 return json.loads(subprocess.check_output(['git','-C',str(p.parent/'strata-pr10838'),'show',head+':app/host/src/locales/'+lang+'.json']))
en=read('en'); sv=read('sv')
edits={
's2531':'hälften av experterna (kod, verktyg och bilder behålls): behöver cirka 32 GB RAM, snabbare men sämre på annat än kodning',
's2533':'https://example.com',
's2534':'Coders enda storlek: hälften av experterna, lagrade som IQ3_S (3,5 bitar)',
's2536':'tänker betydligt kortare tid (63 % färre tanketoken, svarar 1,8 gånger så snabbt enligt upphovspersonernas siffror)',
}
changes=[];po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,v in edits.items():
 assert k in en and k in sv
 assert re.findall(r'\{[^}]+\}',en[k])==re.findall(r'\{[^}]+\}',v)
 changes.append({'key':k,'source':en[k],'before':sv[k],'after':v})
 po.append(polib.POEntry(msgctxt=k,msgid=en[k],msgstr=v))
 sv[k]=v
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'candidate.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(edits.values())+'\n')
