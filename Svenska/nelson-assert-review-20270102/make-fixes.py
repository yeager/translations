from pathlib import Path
import json
p=Path(__file__).parent
t=json.loads((p.parent/'nelson-source-coverage-20270101/translations.json').read_text())
f={}
for k,v in t.items():
 if not k.startswith('Assertion failed:'):continue
 w=v.replace('dator %','beräknat %').replace('datoriserade ','beräknade ').replace('datorfelidentifierare','beräknad felidentifierare').replace('datorfelmeddelande','beräknat felmeddelande').replace('datorvarningsidentifierare','beräknad varningsidentifierare').replace('datorvarningsmeddelande','beräknat varningsmeddelande').replace('vanliga uttryck','reguljära uttryck').replace('fyrkantig matris','kvadratmatris').replace('expect suffix','förväntade suffix')
 if w!=v:f[k]=w
f['Native test process supervisor requires an executable for each test.']='Den inbyggda övervakaren av testprocesser kräver en körbar fil för varje test.'
(p/'fixes.json').write_text(json.dumps(f,ensure_ascii=False,indent=2))
