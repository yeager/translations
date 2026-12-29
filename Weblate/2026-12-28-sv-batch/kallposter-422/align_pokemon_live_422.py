import json,polib,re,collections
u={x['context']:x['source'][0] for x in json.load(open('blocked-units-422/pokemon-studio--pokemon-studio.json'))['rows']}
p={e.msgctxt:e for e in polib.pofile('pokemon-current-410.po')}
manual={'event_command_play_sound':'Spela upp ett ljud','event_command_stop_current_sound':'Stoppa aktuellt ljud','event_command_display_screen_animation':'Visa en skärmanimation'}
out={};po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,s in u.items():
 if k in manual:t=manual[k]
 else:
  assert k in p and p[k].msgid==s,k
  t=p[k].msgstr
 assert t and collections.Counter(re.findall(r'\{[^{}]+\}',s))==collections.Counter(re.findall(r'\{[^{}]+\}',t)),k
 out[k]=t;po.append(polib.POEntry(msgctxt=k,msgid=s,msgstr=t,flags=[] if k in manual else ['fuzzy']))
json.dump(out,open('pokemon-sv-weblate-422.json','w'),ensure_ascii=False,indent=2)
po.save('pokemon-weblate-422.po')
d=polib.POFile();d.metadata=po.metadata
for e in po:
 if e.msgctxt in manual:d.append(e)
d.save('pokemon-delta-422.po')
print(len(out),'aktuella nycklar,',len(manual),'granskade')
