import json,re,xml.etree.ElementTree as ET
from pathlib import Path
import polib
B=Path(__file__).parent;src=json.load(open(B/'batch-124-current-source-and-translations.json'))
T={
274158:'Svar från cache',274160:'Kräver konfigurerad AI-översättning',274162:'AI-verktyg',274164:'MCP-verktyg',274166:'Inläggsspråk identifierat',274168:'Kör AI-verktyget en gång för varje inkommande objekt',274170:'Anropa ett verktyg på en konfigurerad MCP-server',274172:'Körs när språket i ett nytt eller redigerat inlägg har identifierats',274174:'Utför AI-förslaget: %{action}',274176:'AI-förslag',274178:'Dessa objekt har var sitt åtgärdsförslag från AI. Avmarkera de objekt vars förslag du inte håller med om och utför de övriga tillsammans.',274180:{'one':'När dessa har hanterats visas ytterligare %{count} förslag.','other':'När dessa har hanterats visas ytterligare %{count} förslag.'},274182:{'one':'Utför %{count} föreslagen åtgärd','other':'Utför %{count} föreslagna åtgärder'},274186:'Markera alla förslag',274188:'Markera granskningsobjekt %{id}',274190:'Granskningsobjekt %{id}',274192:'Säkerhet: %{percent} %',274194:'Det finns inga väntande granskningsobjekt med AI-förslag.',274196:{'one':'Utför den föreslagna åtgärden för %{count} granskningsobjekt?','other':'Utför de föreslagna åtgärderna för %{count} granskningsobjekt?'},274198:{'one':'Utför den föreslagna åtgärden för %{count} granskningsobjekt? %{destructive} av de valda åtgärderna går inte att ångra.','other':'Utför de föreslagna åtgärderna för %{count} granskningsobjekt? %{destructive} av de valda åtgärderna går inte att ångra.'},274200:'Objekt',274204:'Orsak',274208:'Föreslagen åtgärd',274212:'Tillämpar…',274214:'Utförd',274216:'Redan hanterat',274218:'Mer information krävs. Öppna objektet för att utföra åtgärden.',274220:'Ämnet är inte övertaget. Öppna objektet för att ta över ämnet och utföra åtgärden.',274222:'Ämnet har tagits över av en annan användare. Öppna objektet för mer information.',274224:'Föreslå med AI',274226:'AI-förslag',274228:'Klassificeringen har uppdaterats'}
assert {x['id'] for x in src}==set(T)
props=[];po=polib.POFile();po.metadata={'Project-Id-Version':'discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Swedish localization review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
issues=[];forms_total=0
for x in src:
 i=x['id'];a=x['text'];b=T[i];props.append({'stringId':i,'fileId':x['fileId'],'source':a,'text':b});srcforms=a if isinstance(a,dict) else {'none':a};dstforms=b if isinstance(b,dict) else {'none':b};forms_total+=len(srcforms)
 if set(srcforms)!=set(dstforms):issues.append({'id':i,'type':'plural-categories'})
 for form,en in srcforms.items():
  sv=dstforms.get(form,'');pa=set(re.findall(r'%\{[^}]+\}',en));pb=set(re.findall(r'%\{[^}]+\}',sv))
  if pa!=pb:issues.append({'id':i,'form':form,'type':'placeholders','source':sorted(pa),'target':sorted(pb)})
  if en.count('…')!=sv.count('…'):issues.append({'id':i,'form':form,'type':'ellipsis'})
  e=polib.POEntry(msgid=en,msgstr=sv,comment=x.get('context',''),msgctxt=f'crowdin-string-id:{i}')
  if form!='none':e.msgid_plural=srcforms.get('other',en);e.msgstr_plural={'0':dstforms['one'],'1':dstforms['other']}
  po.append(e)
(B/'batch-124-proposed.json').write_text(json.dumps(props,ensure_ascii=False,indent=2)+'\n');po.save(str(B/'batch-124-reviewed.po'))
(B/'batch-124-sv-only.txt').write_text('\n'.join(re.sub(r'%\{[^}]+\}','',v).strip() for x in T.values() for v in (x.values() if isinstance(x,dict) else [x]))+'\n')
root=ET.parse('/home/yeager/.cache/swedish-tm-readonly/sv-discourse.tmx').getroot();mem={}
for tu in root.findall('.//tu'):
 vals={(v.get('lang') or v.get('{http://www.w3.org/XML/1998/namespace}lang')):''.join(seg.itertext()).strip() for v in tu.findall('./tuv') for seg in v if seg.tag.endswith('seg')};en=vals.get('en') or vals.get('en-US') or vals.get('en-GB');sv=vals.get('sv') or vals.get('sv-SE') or vals.get('sv_SE')
 if en and sv:mem.setdefault(en,set()).add(sv)
matches=[]
for p in props:
 ss=p['source'] if isinstance(p['source'],dict) else {'none':p['source']};tt=p['text'] if isinstance(p['text'],dict) else {'none':p['text']}
 for form,en in ss.items():
  if en in mem:matches.append({'stringId':p['stringId'],'form':form,'source':en,'targets':sorted(mem[en]),'proposed':tt[form]})
(B/'batch-124-tm-check.json').write_text(json.dumps({'exactMatches':matches,'count':len(matches)},ensure_ascii=False,indent=2)+'\n')
target=' '.join(v for x in T.values() for v in (x.values() if isinstance(x,dict) else [x]))
check={'strings':len(props),'forms':forms_total,'placeholder_plural_ellipsis_checks':'passed' if not issues else 'failed','issues':issues,'tripled_letters':'none' if not re.search(r'([A-Za-zÀ-ž])\1\1',target) else 'found','markup_accelerators_links':False}
(B/'batch-124-custom-checks.json').write_text(json.dumps(check,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'strings':len(props),'forms':forms_total,'issues':issues,'tmMatches':matches},ensure_ascii=False,indent=2))
