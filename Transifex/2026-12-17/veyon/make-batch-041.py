import json
from pathlib import Path
P=Path('.');rows=[r for r in json.loads((P/'live-rows.json').read_text()) if r['resource'].endswith(':admin-manual')][950:1000]
T={
961:'Privat TLS-nyckelfil',
963:'Sökvägsvariabler',
969:'Den här variabeln expanderas till den systemgemensamma katalogen för Veyons programdata, till exempel :file:`C:\\ProgramData\\Veyon` i Windows eller :file:`/etc/veyon` i Linux.',
970:'Den här variabeln expanderas till den inloggade användarens hemkatalog (användarprofil), till exempel :file:`C:\\Users\\Admin` i Windows eller :file:`/home/admin` i Linux.',
979:'Veyon kan använda flera valfria miljövariabler för att åsidosätta standardvärden vid körning, till exempel för sessions-ID, loggnivå och autentiseringsnycklar.',
982:'Den här variabeln åsidosätter sessions-ID:t och läses av Veyon Server. I fleranvändarläget, där flera lokala sessioner och fjärrsessioner körs på samma värd, måste varje Veyon Server-instans använda olika portnummer för att undvika konflikter. Servern lägger därför till miljövariabelns numeriska värde till de konfigurerade :ref:`nätverksportnumren <RefNetworkPortNumbers>`. I :ref:`nätverksobjektkatalogen <RefNetworkObjectDirectory>` måste du ange det fullständiga portnumret (Veyon Server-porten plus sessions-ID) tillsammans med datorns namn eller IP-adress, till exempel ``192.168.2.3:11104``.',
986:'Bakände för nätverksobjektkatalogen',
988:'Bakände för användargrupper',
990:'Standardfelström',
991:'Windows-händelselogg',
1000:'Sessionsinställningar'
}
proposals=[]
for j,text in T.items():
 r=rows[j-951];proposals.append({'row':j,'translation_id':r['translation_id'],'resource':r['resource'],'source':r['source_forms'],'old':r['target_forms'],'target':text,'basis':'Manual row-by-row review of Veyon WebAPI, path variables and configuration terminology; technical meaning and RST checked.'})
(P/'review-batch-041.json').write_text(json.dumps(proposals,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-041-input.txt').write_text('\n'.join(x['target'] for x in proposals)+'\n');print('proposals',len(proposals))
