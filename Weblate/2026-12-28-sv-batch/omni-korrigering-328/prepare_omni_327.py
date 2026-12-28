import json,polib
from pathlib import Path
fix={
 'social.shortpost.title':'Kortinlägg',
 'social.photofeed.title':'Bildflöde',
 'social.pinboard.title':'Anslagstavlor',
 'social_analytics.cards.period':'Tidsperiod',
 'social_analytics.col.period':'Tidsperiod',
 'social_analytics.extras.periods.a':'Tidsperiod',
 'social_monitor.form.rd_time_label':'Tidsperiod',
 'research.col.period':'Tidsperiod',
 'tube.shell.guide':'Handledning',
 'canvas.settings.rendering':'Renderingsläge',
 'washmybelly.games.fact.policy':'Policy',
 'music.eq.title':'Ljudutjämnare',
}
a={x['context']:x for x in json.load(open('omniget-live-checks.json'))}
out={};expected={};p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,t in fix.items():
 x=a[k];src=x['source'][0];old=x['target'][0]
 if old==t:continue
 expected[k]=old;z=out
 for part in k.split('.')[:-1]:z=z.setdefault(part,{})
 z[k.split('.')[-1]]=t
 p.append(polib.POEntry(msgctxt=k,msgid=src,msgstr=t))
json.dump(out,open('omni-327.json','w'),ensure_ascii=False,indent=2)
json.dump(expected,open('omni-327-expected.json','w'),ensure_ascii=False,indent=2)
p.save('omni-327.po')
print(len(p))
