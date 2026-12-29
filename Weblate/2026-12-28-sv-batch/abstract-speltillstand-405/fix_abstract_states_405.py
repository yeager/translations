import polib,pathlib,re,collections
P=pathlib.Path
src=polib.pofile('live-sources/abstract-play/gameslib-results/source.po')
fix={}
for i,e in enumerate(src):
 m=re.fullmatch(r"\{\{player\}\} changed the state of (their own|their opponent's) piece at \{\{where\}\} from (fixed|mobile) to (fixed|mobile)\.",e.msgid)
 if m:
  owner,old,new=m.groups()
  piece='sin egen pjäs' if owner=='their own' else 'motståndarens pjäs'
  states={'fixed':'orörlig','mobile':'rörlig'}
  fix[i]='{{player}} ändrade '+piece+' på {{where}} från '+states[old]+' till '+states[new]+'.'
 elif e.msgid=='{{player}} captured a total of {{count}} stone from the following pits (in order): {{pits}}':
  fix[i]='{{player}} tog stenar från följande gropar i ordning. Antal: {{count}}. Gropar: {{pits}}'
assert len(fix)==5,fix
rx=re.compile(r'\{\{[^{}]+\}\}')
for i,s in fix.items():assert collections.Counter(rx.findall(src[i].msgid))==collections.Counter(rx.findall(s))
seen=set()
for f in P('.').glob('abstract-results-reviewed-*.tsv'):
 out=[]
 for l in f.read_text().splitlines():
  i,t=l.split('|',1);i=int(i)
  if i in fix:t=fix[i];seen.add(i)
  out.append(str(i)+'|'+t)
 f.write_text('\n'.join(out)+'\n')
assert seen==set(fix)
print('Korrigerade',sorted(fix))
