import csv, json, re
from datetime import datetime, timezone
from pathlib import Path
import polib

base=Path(__file__).parent
po_path=base/'gweather-locations.main.sv.reviewed.po'
p=polib.pofile(str(po_path))
entries=[e for e in p if not e.obsolete and (e.msgid or e.msgid_plural)]
assert len(entries)==4927
changes={
 243: ('USA:s avlägsna mindre öar','Locations.xml beskriver en grupp avlägset belägna amerikanska öar i södra Stilla havet; namnet lokaliseras som svensk sakprosa.'),
 257: ('Västra Kongo','Källkommentaren avser tidszonen i västra delen av Demokratiska republiken Kongo; väderstrecket ska översättas.'),
 259: ('Palmer-stationen (chilensk tid)','Källan avser forskningsstationen Palmer och tidszonen i fastlands-Chile; översätt station och tidszonsbeskrivning.'),
 261: ('Showa-stationen','Källkommentaren anger en japansk forskningsstation; station är ett översättningsbart huvudord.'),
 262: ('Mawson-stationen','Källkommentaren anger en australisk forskningsstation; station är ett översättningsbart huvudord.'),
 263: ('Vostok-stationen','Källkommentaren anger en rysk forskningsstation; station är ett översättningsbart huvudord.'),
 264: ('Davis-stationen','Källkommentaren anger en australisk forskningsstation; station är ett översättningsbart huvudord.'),
 265: ('Casey-stationen (västaustralisk tid)','Källan avser en forskningsstation och tidszonen i Western Australia; översätt båda beskrivande leden.'),
 266: ("Dumont d'Urville-stationen",'Källkommentaren anger en fransk forskningsstation; behåll personnamnet och översätt station.'),
 267: ('McMurdo-stationen (nyzeeländsk tid)','Källan avser en amerikansk forskningsstation som följer Nya Zeelands tid; rätta även svensk adjektivstavning.'),
 268: ('Amundsen-Scott-stationen på Sydpolen (nyzeeländsk tid)','Källan avser den amerikanska forskningsstationen vid Sydpolen; använd etablerad svensk benämning och nyzeeländsk.'),
 269: ('Östra Kazakstan','Svensk landsnamnsform är Kazakstan, inte Kazakhstan.'),
 270: ('Västra Kazakstan','Svensk landsnamnsform är Kazakstan, inte Kazakhstan.'),
 280: ('Centralvästlig tid','Källan avser den inofficiella centrala västliga tidszonen i sydvästra Australien; sammansättningen görs idiomatisk på svenska.'),
 288: ('Lord Howeön','Svensk geografisk namnform för Lord Howe Island; styrkt av svenska världstidslistor.'),
 289: ('Tahiti / Sällskapsöarna','Svensk namnform för Society Islands enligt EU-rådets Utländska namn på svenska; Tahiti behålls.'),
 290: ('Marquesasöarna','Etablerad svensk form för Marquesas Islands enligt Utländska namn på svenska.'),
 291: ('Gambieröarna','Etablerad svensk geografisk namnform för Gambier Islands.'),
 292: ('Västindonesisk tid','Tidszonsnamnet avser de västra öarna i Indonesien; en sammansatt riktningsform är idiomatisk svenska.'),
 293: ('Centralindonesisk tid','Tidszonsnamnet avser Indonesiens centrala öar; en sammansatt riktningsform är idiomatisk svenska.'),
 294: ('Östindonesisk tid','Tidszonsnamnet avser Indonesiens östra öar; en sammansatt riktningsform är idiomatisk svenska.'),
 295: ('Gilbertöarna','Etablerad svensk form för Gilbert Islands.'),
 296: ('Phoenixöarna','Etablerad svensk form för Phoenix Islands enligt Utrikes namnbok.'),
 297: ('Linjeöarna','Svensk alternativnamnform för Line Islands enligt Utländska namn på svenska.'),
 300: ('Nya Zeelands huvudöar','Källkommentaren förklarar att detta avser Nordön och Sydön; huvudöar är naturligare på svenska än fastland för en östat.'),
 301: ('Chathamöarna','Etablerad svensk form för Chatham Islands.'),
 304: ('Wakeön','Svensk namnform för Wake Island.'),
 307: ('Amapá / östra Pará','Östra är ett översättningsbart väderstreck; återställ också den portugisiska accenten i Pará.'),
 312: ('Ceará, Maranhão, Paraíba, Piauí, Rio Grande do Norte','Återställ diakritiska tecken i de brasilianska delstatsnamnen; namnleden ska bevaras.'),
 316: ('Västra Pará, Rondônia','Översätt väderstrecket och bevara accenten i de brasilianska namnleden.'),
 319: ('Brasília-tid','Källkommentaren anger Brasíliatiden som Brasiliens officiella bastidszon; tidsordet översätts.'),
 320: ('Chiles fastland','Källkommentaren skiljer Chiles fastland från Påskön; Chiles fastland är idiomatisk svenska.'),
}
assert len(changes)==32
lines=po_path.read_text(encoding='utf-8').splitlines(keepends=True)
audit_rows=[]; new_count=0; corrected_count=0
for i in range(241,321):
 e=entries[i-1]
 old=e.msgstr
 if i in changes:
  new,note=changes[i]
  assert old != new, (i,e.msgid,old,new)
  if old==e.msgid: new_count+=1; status='Ny översättning'
  else: corrected_count+=1; status='Rättad'
  start=e.linenum-1
  next_entry=entries[i] if i<len(entries) else None
  end=(next_entry.linenum-1) if next_entry else len(lines)
  hits=[j for j in range(start,end) if re.match(r'^msgstr\s+"',lines[j])]
  if len(hits)!=1: raise SystemExit(f'Expected one simple msgstr for entry {i}; got {hits}')
  escaped=new.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')
  lines[hits[0]]=f'msgstr "{escaped}"\n'
 else:
  new=old; note='Tidszonsnamn, ögrupp eller ortnamn kontrollerat mot källkommentaren, Locations.xml och svensk TM; befintlig form behålls.'
  status='Granskad – oförändrad'
 audit_rows.append([str(i),e.msgctxt or '',e.msgid,old,new,status,note])
# Update only reviewer metadata after patching target msgstr lines.
text=''.join(lines)
text=re.sub(r'"PO-Revision-Date: [^"\\]*(?:\\n)"', lambda m:'"PO-Revision-Date: '+datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M+0000')+'\\n"',text,count=1)
po_path.write_text(text,encoding='utf-8')
with (base/'review-audit-2026-12-04.tsv').open('a',encoding='utf-8',newline='') as f:
 csv.writer(f,delimiter='\t',lineterminator='\n').writerows(audit_rows)
review_path=base/'review-changes.json'; review=json.loads(review_path.read_text(encoding='utf-8'))
indices=set(review.get('reviewed_entry_indices',[]))|set(range(241,321))
review['reviewed_entry_indices']=sorted(indices);review['reviewed_unique_entries']=len(indices);review['remaining_entries']=4927-len(indices)
review['new_translations']=review.get('new_translations',0)+new_count
review['corrected_existing']=review.get('corrected_existing',0)+corrected_count
review['batch_241_320']={'reviewed_rows':80,'new_translations':new_count,'corrected_existing':corrected_count,'corrected_indices':[i for i in changes if entries[i-1].msgstr!=entries[i-1].msgid],'new_indices':[i for i in changes if entries[i-1].msgstr==entries[i-1].msgid],'tm_matches_checked_manually':True,'source':'latest POT comments, upstream Locations.xml, Swedish Utrikes Namnbok, and manually checked Swedish TM'}
for i in changes:
 e=entries[i-1];old=e.msgstr;new=changes[i][0]
 review['changes'].append({'index':i,'msgid':e.msgid,'context':e.msgctxt or None,'old':old,'new':new,'reason':changes[i][1],'batch':'241-320'})
review_path.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'reviewed_rows':80,'new_translations':new_count,'corrected_existing':corrected_count,'batch_changes':len(changes),'reviewed_unique_entries':len(indices),'remaining_entries':4927-len(indices)},ensure_ascii=False))
