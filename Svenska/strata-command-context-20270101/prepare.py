import json,subprocess,re,polib
from pathlib import Path
p=Path(__file__).parent
repo=p.parent/'strata-pr10838'
head='1bca27508caca49d170d4e9dfe6ad1c30f2e3d21'
def read(lang):
 return json.loads(subprocess.check_output(['git','-C',str(repo),'show',head+':app/host/src/locales/'+lang+'.json']))
en=read('en');sv=read('sv')
edits={
's2353':'project-brief.md',
's2354':'project-brief.pdf',
's2356':'inläsning av prompt',
's2447':'your-next-idea.md',
's2783':'En mening. Assistenten läser den för att avgöra när verktyget ska användas.',
's2787':'Till exempel: curl -I https://example.com',
's2788':'Assistenten kan skicka text till kommandot. Kommandot läser den från miljövariabeln STRATA_INPUT. Utskriften skickas tillbaka till assistenten.',
}
changes=[];po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,v in edits.items():
 assert k in en and k in sv and sv[k]!=v
 assert re.findall(r'\{[^}]+\}',en[k])==re.findall(r'\{[^}]+\}',v)
 changes.append({'key':k,'source':en[k],'before':sv[k],'after':v})
 po.append(polib.POEntry(msgctxt=k,msgid=en[k],msgstr=v))
 sv[k]=v
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'candidate.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(edits.values())+'\n')
