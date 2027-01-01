import json,re,polib
from pathlib import Path
from fluent.syntax import FluentParser,ast
p=Path(__file__).parent
rows=json.loads((p/'inventory.json').read_text())
edits={
 'helper-box-room-shortfall':'= Luft har { $available } GB ledigt, men det du valt kräver { $needed } GB.',
 'drive-partitions-not-noted':'= Lufts partitioner saknas i uppgifterna från Meet Luft',
 'problem-firmware':'= Det gick inte att öppna inställningarna för firmware.',
}
notes={
 'check-firmware-key-delete':'Tangentnamn, kommentaren anger Delete eller Del. Bevara tangentens märkning.',
 'logs-not-saved':'Prova Luft är namnet på provläget. Felvariabeln bevarad.',
 'helper-not-started':'Hjälpprogram och felvariabel motsvarar källan.',
 'helper-stopped':'Stoppat hjälpprogram, ingen variabel i källan.',
 'helper-stopped-because':'Felbeskrivningen förs vidare som variabel.',
 'helper-pipe-hijacked':'Namnet på röret är en variabel.',
 'helper-box-room-shortfall':'Ledigt utrymme uttrycks idiomatiskt och båda GB-värdena bevaras.',
 'drive-remove-failed':'Windows och partition motsvarar källan.',
 'drive-live-no-volume':'Partition och volym hålls isär.',
 'drive-new-live-no-volume':'Ny partition utan volym.',
 'drive-partitions-not-noted':'Uppgifter från Meet Luft är tydligare än anteckningar.',
 'drive-partitions-gone':'Försvunna partitioner motsvarar källan.',
 'drive-start-partition-gone':'Startpartitionens frånvaro framgår.',
 'drive-start-partition-not-listed':'Partitionstabellen bevarad.',
 'drive-esp-full':'EFI-systempartition och startfiler motsvarar källan.',
 'luft-no-start-entry':'Startpost motsvarar start entry.',
 'meet-logs-failed':'Prova Luft och loggar bevarade.',
 'problem-check':'Plattformsval och båda grenarna bevarade.',
 'problem-restart':'Förbereda omstarten motsvarar set up the restart.',
 'problem-firmware':'Firmware används enligt Lufts ordlista.',
 'problem-folders':'Gå igenom mapparna motsvarar look through.',
 'problem-sticks':'USB-minnen motsvarar kontexten.',
 'problem-luft':'Lufts disk bevarad.',
 'room-erase-volume-name':'Endast variabler och skiljetecken, oförändrade.',
 'room-erase-volume':'Endast variabler och skiljetecken, oförändrade.',
 'ready-box-packed':'Storlek och kodvillkor bevarade.',
 'luft-checking':'Pågående diskundersökning motsvarar källan.',
 'stick-offer':'Endast namn och storlek, oförändrade.',
 'stick-drive-detail':'Endast storlek och innehåll, oförändrade.',
}
assert set(notes)=={r['key'] for r in rows}
po=polib.POFile();po.metadata={'Project-Id-Version':'Luft Meet review','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review','Language-Team':'Swedish'}
changes=[];texts=[]
for r in rows:
 k=r['key'];src=r['body'];before=r['translation']['body'];after=edits.get(k,before)
 assert set(re.findall(r'\{\s*([$-][\w-]+)',src))==set(re.findall(r'\{\s*([$-][\w-]+)',after)),k
 for b in [src,after]:
  parsed=FluentParser().parse(k+' '+b).body
  assert len(parsed)==1 and isinstance(parsed[0],ast.Message),k
 changes.append({'key':k,'file':r['file'],'source':src,'before':before,'after':after,'decision':'edited' if k in edits else 'retained','reason':notes[k]})
 po.append(polib.POEntry(msgctxt=k,msgid=src[2:],msgstr=after[2:]));texts.append(after[2:])
po.save(str(p/'catalog.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(texts)+'\n')
print('Reviewed',len(changes),'edited',len(edits))
