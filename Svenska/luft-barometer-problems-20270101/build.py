import json,re,polib
from pathlib import Path
from fluent.syntax import FluentParser,ast
p=Path(__file__).parent
rows=json.loads((p/'inventory.json').read_text())
notes={
'barometer-cpu-unnamed':'Processor är samma svenska och engelska ord, här ett reservnamn.',
'barometer-process-container':'Container är etablerad teknisk term för körmiljön.',
'barometer-cpu-title':'Processor är korrekt svensk rubrik.',
'barometer-preferences-speed-normal':'Normal är svensk benämning på hastighetsläget.',
'barometer-preferences-celsius':'Temperaturskalans namn behålls.',
'barometer-preferences-fahrenheit':'Temperaturskalans namn behålls.',
'barometer-group-system':'System är ett svenskt ord.',
'barometer-column-pid':'PID är vedertagen förkortning för process-ID.',
'barometer-column-cpu':'CPU är vedertagen förkortning.',
'barometer-column-gpu':'GPU är vedertagen förkortning.',
'barometer-state-zombie':'Zombie är svensk teknisk benämning på processtillståndet.',
'barometer-details-process':'Process är svenska och PID-variabeln bevaras.',
'barometer-details-cpu':'Processor är korrekt svensk benämning.',
'barometer-details-disk':'Disk är korrekt svensk benämning.',
'barometer-details-program':'Program är korrekt svensk benämning.',
'barometer-priority-normal':'Normal är korrekt prioritetsnivå.',
'barometer-memory-cache':'Cache används som svensk datorterm för cacheminne.',
'barometer-memory-system':'System avser systemets minne.',
'barometer-swap-kind-partition':'Partition är korrekt svensk benämning.',
'barometer-drive-kind-ssd':'SSD är vedertagen förkortning.',
'barometer-network-kind-ethernet':'Ethernet är ett standardnamn.',
'barometer-network-kind-vpn':'VPN är vedertagen förkortning.',
'barometer-network-signal':'Signal är korrekt svensk benämning.',
'barometer-network-adapter':'Nätverksadapter förtydligar sammanhanget.',
'barometer-network-mtu':'MTU är vedertagen förkortning.',
'barometer-battery-status':'Status är korrekt svensk benämning.',
}
assert set(notes)=={r['key'] for r in rows}
po=polib.POFile();po.metadata={'Project-Id-Version':'Luft Barometer flagged review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
changes=[];texts=[]
for r in rows:
 k=r['key'];src=r['body'];before=r['translation']['body'];after='= Nätverksadapter' if k=='barometer-network-adapter' else before
 assert set(re.findall(r'\{\s*([$-][\w-]+)',src))==set(re.findall(r'\{\s*([$-][\w-]+)',after))
 for b in [src,after]:
  parsed=FluentParser().parse(k+' '+b).body
  assert len(parsed)==1 and isinstance(parsed[0],ast.Message),k
 changes.append({'key':k,'file':r['file'],'source':src,'before':before,'after':after,'decision':'edited' if after!=before else 'retained','reason':notes[k]})
 po.append(polib.POEntry(msgctxt=k,msgid=src[2:],msgstr=after[2:]));texts.append(after[2:])
po.save(str(p/'catalog.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(texts)+'\n')
print('Reviewed',len(changes))
