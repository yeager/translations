from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download,session,BASE
fixes={
'cli':{
'serve.noAuthNotLoopback':'Starten avbryts. --no-auth är bara tillåtet när tjänsten lyssnar på en loopback-adress. Adressen i --host {{host}} är inte en loopback-adress.\nOm du stänger av inloggningen på en adress i det lokala nätverket får alla enheter i samma undernät åtkomst till hela samlingen och API:erna för skrivning.',
'serve.noToken':'Starten avbryts. --host {{host}} tillåter andra enheter att ansluta och datorn har ännu ingen åtkomsttoken.\nOm tjänsten startas så här kan alla enheter i samma undernät läsa hela samlingen och anropa API:erna för skrivning.\nKör `peach token` för att skapa och visa tokenen (lagras i {{path}}) och starta sedan igen. För enbart lokal användning väljer du --host 127.0.0.1.'
},
'navigation':{'durationFilter.invalid':'Ange en giltig varaktighet som är minst 0. Den övre gränsen måste vara större än 0.'}
}
rows=[];po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
def parent(d,k):
 a=k.split('.')
 for x in a[:-1]:d=d[x]
 return d,a[-1]
for c,fs in fixes.items():
 r=session.get(BASE+f'/api/translations/peach/{c}/sv/file/',params={'format':'po'},timeout=90);r.raise_for_status()
 entries={e.msgctxt:e for e in polib.pofile(r.text) if e.msgctxt}
 live=json.loads(download('peach',c));time.sleep(1)
 for k,v in fs.items():
  d,key=parent(live,k);e=entries[k]
  assert not e.fuzzy and e.msgstr==d[key] and e.msgstr!=v,(c,k)
  rows.append(dict(component=c,key=k,source=e.msgid,before=d[key],after=v))
  po.append(polib.POEntry(msgctxt=c+'.'+k,msgid=e.msgid,msgstr=v))
(p/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(r['after'] for r in rows)+'\n')
