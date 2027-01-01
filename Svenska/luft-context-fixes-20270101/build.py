import json,re,polib
from pathlib import Path
from fluent.syntax import FluentParser,ast
p=Path(__file__).parent
rows=json.loads((p.parent/'luft-problem-index-20270101/problems.json').read_text())
edits={
 ('settings-system','settings-region-language-next-sign-in'):('= Öppna appar byter språk när de startas om','Den aktuella källan nämner inte inloggningsskärmen.'),
 ('seasons','sound'):('= Ljud\n    .description = Regn med åska vid oväder. Ljudet tystnar under samtal.','Regn förekommer även utan åska.'),
 ('taskbar-and-start','quick-settings-log-out'):('= Logga ut…','Ellipsen i källan markerar fortsatt dialog.'),
 ('taskbar-and-start','quick-settings-restart'):('= Starta om…','Ellipsen i källan markeras även på svenska.'),
 ('taskbar-and-start','quick-settings-power-off'):('= Stäng av…','Ellipsen i källan markeras även på svenska.'),
 ('sign-in-lock-and-session','end-session-power-off-updates-title'):('= Vill du installera uppdateringen och stänga av datorn?','En uppdatering och en bekräftelsefråga.'),
 ('sign-in-lock-and-session','end-session-restart-updates-title'):('= Vill du installera uppdateringen och starta om?','En uppdatering och en bekräftelsefråga.'),
 ('sign-in-lock-and-session','end-session-update-restart-title'):('= Vill du starta om och installera uppdateringen?','En uppdatering, åtgärdernas ordning och frågeform bevaras.'),
}
po=polib.POFile();po.metadata={'Project-Id-Version':'Luft contextual corrections','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
changes=[];texts=[]
for r in rows:
 ident=(r['area'],r['key'])
 if ident not in edits:continue
 after,reason=edits[ident];src=r['source']
 for b in [src,after]:
  parsed=FluentParser().parse(r['key']+' '+b).body
  assert len(parsed)==1 and isinstance(parsed[0],ast.Message),ident
 assert set(re.findall(r'\{\s*([$-][\w-]+)',src))==set(re.findall(r'\{\s*([$-][\w-]+)',after)),ident
 changes.append({**r,'after':after,'reason':reason})
 po.append(polib.POEntry(msgctxt='/'.join(ident),msgid=src[2:],msgstr=after[2:]));texts.append(after[2:])
assert len(changes)==len(edits)
po.save(str(p/'catalog.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(texts)+'\n')
print('Built',len(changes))
