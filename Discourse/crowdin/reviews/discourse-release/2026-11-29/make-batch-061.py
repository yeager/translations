import json, polib
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-29')
rows=json.load(open(B/'batch-061-current-source-and-translations.json'))
translations={
240090:'Vad vill du göra med det delade innehållet?',
240092:'Nytt ämne',
240096:'Lägg till i ett svar',
240098:'Sparat. Innehållet läggs till nästa gång du öppnar ett svar.',
240100:'''{ HAS_UNREAD_AND_NEW, select,
  true {
    { UNREAD, plural,
         =0 {}
        one {Det finns <a href="{unreadUrl}"># oläst ämne</a>}
      other {Det finns <a href="{unreadUrl}"># olästa ämnen</a>}
    }
    { NEW, plural,
         =0 {}
        one { och <a href="{newUrl}"># nytt</a> ämne kvar,}
      other { och <a href="{newUrl}"># nya</a> ämnen kvar,}
    }
  }
  false {
    { UNREAD, plural,
         =0 {}
        one {Det finns <a href="{unreadUrl}"># oläst</a> ämne kvar,}
      other {Det finns <a href="{unreadUrl}"># olästa</a> ämnen kvar,}
    }
    { NEW, plural,
         =0 {}
        one {Det finns <a href="{newUrl}"># nytt</a> ämne kvar,}
      other {Det finns <a href="{newUrl}"># nya</a> ämnen kvar,}
    }
  }
  other {}
}
{ HAS_CATEGORY, select,
  true { eller bläddra bland andra ämnen i {categoryLink}}
  false { eller <a href="{basePath}/latest">visa de senaste ämnena</a>}
  other {}
}''',
240102:'Ursprungligen på %{language}',
240104:'Klicka för att visa originalet',
240106:'Tryck här för att visa originalet',
240108:'Klicka för att visa översättningen',
240110:'Tryck här för att visa översättningen',
240112:'Riskzon',
240114:'Ta bort den här kategorin',
240116:'När kategorin har tagits bort går den och dess inställningar inte att återställa. Ämnena i kategorin måste flyttas till en annan kategori först.',
240118:'Det går inte att ta bort den här kategorin',
240120:'Kräver insticksmodulen %{plugin_name}',
240122:'Inte tillgänglig',
240124:'Be en administratör aktivera insticksmodulen %{plugin_name}',
240126:'Ta bort alla',
240128:'ämnen som har skapats eller fått svar de senaste dagarna',
240130:'Använd gemena bokstäver, siffror och ett enkelt bindestreck mellan orden.',
240134:'Källa för OpenGraph-bilder',
240136:'Välj hur förhandsvisningsbilder från OpenGraph ska tillhandahållas för ämnen som saknar en egen bild.',
240138:'Använd en uppladdad bild',
240140:'Skapa en bild per ämne',
240142:'Skapa OG-bilder för ämnen',
240144:'Skapa automatiskt förhandsvisningsbilder från OpenGraph för ämnen som saknar en bild. Bilden använder ämnets rubrik, kategori och webbplatsens färger.',
240146:'Förhandsvisning av genererad OG-bild',
240148:'Förhandsvisning av automatiskt genererade OpenGraph-bilder för ämnen som saknar bilder. Ange ett ämnes-ID för att testa.',
240154:'t.ex. 123',
240156:'Ange ett ämnes-ID och klicka på Skapa för att förhandsvisa.',
240158:'Det gick inte att skapa en förhandsvisning. Kontrollera ämnes-ID:t och försök igen.',
240160:'GIF-bilder',
240162:'Konfigurera GIF-väljaren så att användare kan söka efter och infoga GIF-bilder i inlägg och chattmeddelanden. Texten i dialogrutan kan anpassas under customize/site_texts.',
240170:'Visa incheckning %{sha} på GitHub',
}
plural={240164:{'one':'Du använder den senaste versionen, men %{count} ny ändring är tillgänglig.','other':'Du använder den senaste versionen, men %{count} nya ändringar är tillgängliga.'}}
proposed=[]
for r in rows:
 sid=r['id']
 if sid in plural:
  for form,text in plural[sid].items():proposed.append({'stringId':sid,'languageId':'sv','text':text,'pluralCategoryName':form})
 else:proposed.append({'stringId':sid,'languageId':'sv','text':translations[sid]})
(B/'batch-061-proposed.json').write_text(json.dumps(proposed,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Discourse','PO-Revision-Date':'2026-11-30 00:00+0000','Last-Translator':'Daniel Nylander','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 sid=r['id']; source=r['text'];
 if sid==240164:
  e=polib.POEntry(msgctxt=str(sid),msgid=source['one'],msgid_plural=source['other'],msgstr_plural={0:plural[sid]['one'],1:plural[sid]['other']});po.append(e)
 else:po.append(polib.POEntry(msgctxt=str(sid),msgid=source,msgstr=translations[sid]))
po.save(str(B/'batch-061-reviewed.po'))
print('proposed forms',len(proposed),'strings',len(rows))
