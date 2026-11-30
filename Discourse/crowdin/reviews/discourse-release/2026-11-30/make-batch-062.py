import json,polib,re
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30')
translations={
38558:{'one':'Byte','other':'Byte'},
38606:{'one':'< %{count}s','other':'< %{count}s'},
38608:{'one':'%{count}s','other':'%{count}s'},
38610:{'one':'< %{count}m','other':'< %{count}m'},
38612:{'one':'%{count}m','other':'%{count}m'},
38614:{'one':'%{count}h','other':'%{count}h'},
38616:{'one':'%{count}d','other':'%{count}d'},
38618:{'one':'%{count}mån','other':'%{count}mån'},
38620:{'one':'%{count}år','other':'%{count}år'},
38622:{'one':'> %{count}år','other':'> %{count}år'},
38624:{'one':'%{count}år','other':'%{count}år'},
38630:{'one':'%{count} min','other':'%{count} min'},
38632:{'one':'%{count} timme','other':'%{count} timmar'},
38634:{'one':'%{count} dag','other':'%{count} dagar'},
38638:{'one':'för %{count} min sedan','other':'för %{count} min sedan'},
38640:{'one':'för %{count} timme sedan','other':'för %{count} timmar sedan'},
38642:{'one':'för %{count} dag sedan','other':'för %{count} dagar sedan'},
38644:{'one':'för %{count} månad sedan','other':'för %{count} månader sedan'},
}
rows=json.load(open(B/'batch-062-current-source-and-translations.json'));byid={r['id']:r for r in rows};forms=[]
for sid,cats in translations.items():
 r=byid[sid];src=r['text']
 for cat,target in cats.items():
  if cat not in src:raise SystemExit(f'missing source plural {sid}/{cat}')
  forms.append({'stringId':sid,'languageId':'sv','text':target,'pluralCategoryName':cat})
(B/'batch-062-proposed.json').write_text(json.dumps(forms,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for sid,cats in translations.items():
 src=byid[sid]['text'];e=polib.POEntry(msgctxt=str(sid),msgid=src['one'],msgid_plural=src['other'],msgstr_plural={0:cats['one'],1:cats['other']});po.append(e)
po.save(str(B/'batch-062-reviewed.po'))
(B/'batch-062-sv-only.txt').write_text('\n'.join(p['text'] for p in forms)+'\n')
# Validate exact Crowdin TMX source lookups.
import xml.etree.ElementTree as ET
tmx=ET.parse('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-crowdin.tmx').getroot();mem={}
for tu in tmx.findall('.//tu'):
 vals={v.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):v.findtext('seg','') for v in tu.findall('./tuv')}
 if vals.get('en') and vals.get('sv'):mem.setdefault(vals['en'],[]).append(vals['sv'])
hits=[]
for sid,cats in translations.items():
 for cat,txt in byid[sid]['text'].items():
  if txt in mem:hits.append({'stringId':sid,'pluralCategoryName':cat,'source':txt,'suggestions':mem[txt]})
(B/'batch-062-tm-hits.json').write_text(json.dumps({'exactMatches':hits},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'strings':len(translations),'forms':len(forms),'tmHits':len(hits)},ensure_ascii=False))
