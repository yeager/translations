import json
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,ElementTree
D=Path(__file__).parent;rows=json.loads((D/'ios-source.json').read_text())
tr={
'_alias_placeholder_':'Valfritt',
'_http_connection_unencrypted_':'Okrypterad anslutning (HTTP)',
'_http_connection_unencrypted_footer_':'Dina filer och ditt lösenord skickas till servern utan kryptering. Be administratören aktivera HTTPS.',
'_quota_using_':'Du använder %1$@ av %2$@',
'_on_this_day_':'På den här dagen',
'_filter_':'Filtrera',
'_media_on_this_day_empty_':'Inga foton eller videor från den här dagen under tidigare år',
'_videos_':'Videor',
'_media_date_captured_':'Fotograferingsdatum',
'_e2ee_update_keys_':'Uppdatera krypteringsnycklar',
'_e2ee_keys_updated_':'Krypteringsnycklarna har uppdaterats',
'_albums_list_date_range_':'%1$@ till %2$@',
'_albums_shared_by_':'Delat av %@',
'_albums_leave_album_btn_':'Lämna album',
'_albums_leave_album_popup_title_':'Lämna albumet?',
'_albums_leave_album_popup_desc_':'Albumet visas inte längre bland dina album. Ägaren och de andra som albumet delas med behåller det.',
'_albums_share_album_title_':'Dela album',
'_albums_share_search_prompt_':'Lägg till personer eller grupper',
'_albums_share_people_heading_':'Personer',
'_albums_share_no_people_':'Bara du kan se det här albumet.',
'_albums_share_public_link_':'Offentlig länk',
'_albums_share_public_link_desc_':'Alla som har länken kan se fotona i det här albumet.',
'_photo_map_':'Karta',
'_photo_map_empty_':'Inga platsmärkta foton',
'_photo_map_empty_desc_':'Foton som tagits med en enhet som registrerar plats visas på den här kartan.',
'_places_':'Platser',
'_places_empty_':'Inga platser',
'_places_empty_desc_':'Foton som tagits med en enhet som registrerar plats grupperas här efter stad.',
'_tags_empty_':'Inga taggar',
'_tags_empty_desc_':'Foton som du märker upp i Filer eller i appen Foton grupperas här efter tagg.',
'_photo_folder_empty_':'Inga foton här',
'_photo_folder_empty_desc_':'Mappar med foton eller videor visas här.',
'_use_as_media_folder_':'Använd som mapp för media',
'_tag_no_photos_':'Inga foton eller videor med den här taggen',
'_share_import_item_error_':'Fil %1$d: %2$@',
}
assert len(rows)==len(tr)==35 and {x['source'] for x in rows}==set(tr)
targets=[{'id':x['id'],'key_id':x['key_id'],'key':x['source'],'source':x['source_forms']['other'],'target':tr[x['source']]} for x in rows]
(D/'ios-targets.json').write_text(json.dumps(targets,ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud iOS\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-12 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in targets:po += [f'msgctxt {q("Transifex key: "+x["key"]+"; ID: "+x["id"])}',f'msgid {q(x["source"])}',f'msgstr {q(x["target"])}','']
(D/'ios-reviewed-2026-12-12.sv.po').write_text('\n'.join(po))
tmx=Element('tmx',version='1.4');SubElement(tmx,'header',{'creationtool':'translation-review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'});body=SubElement(tmx,'body')
for x in targets:
 tu=SubElement(body,'tu',{'tuid':x['id']});a=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});SubElement(a,'seg').text=x['source'];b=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});SubElement(b,'seg').text=x['target']
ElementTree(tmx).write(D/'ios-reviewed-2026-12-12.tmx',encoding='utf-8',xml_declaration=True)
(D/'ios-targets.txt').write_text('\n'.join(x['id'] for x in targets)+'\n');print('Prepared',len(targets),'source strings')
