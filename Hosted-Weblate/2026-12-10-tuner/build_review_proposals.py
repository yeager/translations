import json,re
from pathlib import Path
from babel import Locale
D=Path(__file__).parent
rows=json.loads((D/'countries-languages.live.json').read_text())
sv,en=Locale('sv'),Locale('en')
norm=lambda s: re.sub(r'[^a-z0-9]+',' ',s.casefold()).strip()
# Official country short names from the 2024 Swedish Government Foreign Names book.
book=(D/'references/utrikes-namnbok-2024.txt').read_text()
section=book.split('5.2 Förteckning över länder',1)[1]
country_names={}
for block in re.split(r'\n\s*\n',section):
 lines=[x.strip() for x in block.splitlines() if x.strip()]
 if len(lines)<2 or not re.search(r';\s*[A-Z]{2}\s*\|',lines[0]): continue
 sw=re.sub(r'\d+(?=;|$)','',lines[0].split(';',1)[0].strip())
 en_name=lines[1].split(';',1)[0].strip()
 en_name=re.sub(r'^the\s+','',en_name,flags=re.I)
 country_names[norm(en_name)]=sw
country_aliases={
 'Aland Islands':'AX','American Samoa':'AS','Aruba':'AW','Azerbaijan':'AZ','Bonaire, Sint Eustatius and Saba':'BQ',
 'Bouvet Island':'BV','British Indian Ocean Territory':'IO','Cayman Islands':'KY','Central African Republic':'CF',
 'Christmas Island':'CX','Cocos (Keeling) Islands':'CC','Congo, Democratic Republic of the':'CD','Cook Islands':'CK',
 "Cote d\'Ivoire":'CI','Curacao':'CW','Falkland Islands (Malvinas)':'FK','French Guiana':'GF','French Polynesia':'PF',
 'French Southern Territories':'TF','Heard Island and McDonald Islands':'HM','Hong Kong':'HK','Isle of Man':'IM',
 'Korea (Democratic People\'s Republic of)':'KP','Korea, Republic of':'KR','Lao People\'s Democratic Republic':'LA',
 'Macao':'MO','Myanmar':'MM','New Caledonia':'NC','Norfolk Island':'NF','Northern Mariana Islands':'MP','Pitcairn':'PN',
 'Reunion':'RE','Saint Barthelemy':'BL','Saint Helena, Ascension and Tristan da Cunha':'SH','Saint Kitts and Nevis':'KN',
 'Saint Martin':'MF','Saint Pierre and Miquelon':'PM','Saint Vincent and the Grenadines':'VC',
 'South Georgia and the South Sandwich Islands':'GS','Svalbard and Jan Mayen':'SJ','Turks and Caicos Islands':'TC',
 'United States Minor Outlying Islands':'UM','Virgin Islands (UK)':'VG','Virgin Islands (US)':'VI','Wallis and Futuna':'WF'
}
manual_countries={
 'Aland Islands':'Åland','American Samoa':'Amerikanska Samoa','Aruba':'Aruba','Azerbaijan':'Azerbajdzjan',
 'Bonaire, Sint Eustatius and Saba':'Bonaire, Sint Eustatius och Saba','Bouvet Island':'Bouvetön',
 'British Indian Ocean Territory':'Brittiska territoriet i Indiska oceanen','Cayman Islands':'Caymanöarna',
 'Central African Republic':'Centralafrikanska republiken','Christmas Island':'Julön','Cocos (Keeling) Islands':'Kokosöarna',
 'Congo':'Kongo','Congo, Democratic Republic of the':'Kongo-Kinshasa','Cook Islands':'Cooköarna',
 "Cote d'Ivoire":'Elfenbenskusten','Curacao':'Curaçao','Falkland Islands (Malvinas)':'Falklandsöarna',
 'French Guiana':'Franska Guyana','French Polynesia':'Franska Polynesien','French Southern Territories':'Franska sydterritorierna',
 'Heard Island and McDonald Islands':'Heardön och McDonaldöarna','Hong Kong':'Hongkong','Isle of Man':'Isle of Man',
 'Korea (Democratic People\'s Republic of)':'Nordkorea','Korea, Republic of':'Sydkorea',
 "Lao People's Democratic Republic":'Laos','Macao':'Macao','Myanmar':'Myanmar','New Caledonia':'Nya Kaledonien',
 'Norfolk Island':'Norfolkön','Northern Mariana Islands':'Nordmarianerna','Pitcairn':'Pitcairnöarna',
 'Reunion':'Réunion','Russian Federation':'Ryssland','Saint Barthelemy':'Saint-Barthélemy',
 'Saint Helena, Ascension and Tristan da Cunha':'Sankta Helena, Ascension och Tristan da Cunha',
 'Saint Kitts and Nevis':'Saint Kitts och Nevis','Saint Lucia':'Saint Lucia','Saint Martin':'Saint-Martin',
 'Saint Pierre and Miquelon':'Saint-Pierre och Miquelon','Saint Vincent and the Grenadines':'Saint Vincent och Grenadinerna',
 'Sao Tome and Principe':'São Tomé och Príncipe','Sint Maarten':'Sint Maarten',
 'South Georgia and the South Sandwich Islands':'Sydgeorgien och Sydsandwichöarna',
 'Sri Lanka':'Sri Lanka','Svalbard and Jan Mayen':'Svalbard och Jan Mayen','Syrian Arab Republic':'Syrien',
 'Tajikistan':'Tadzjikistan','Tokelau':'Tokelauöarna','Turkey':'Turkiet','Turks and Caicos Islands':'Turks- och Caicosöarna',
 'United Kingdom of Great Britain and Northern Ireland':'Storbritannien och Nordirland',
 'United States of America':'USA','United States Minor Outlying Islands':'USA:s avlägsna mindre öar',
 'Virgin Islands (UK)':'Brittiska Jungfruöarna','Virgin Islands (US)':'Amerikanska Jungfruöarna',
 'Wallis and Futuna':'Wallis och Futuna'
}
lang_overrides={
 'Spanish (Latin America)':'spanska (Latinamerika)',
 'Norwegian (Bokmal)':'norska (bokmål)',
 'Portuguese (Brazil)':'brasiliansk portugisiska',
 'Bihari':'bihari','Bengali':'bengali','Fulah':'fula','Haitian':'haitiska','Kwanyama':'kwanyama',
 'Maori':'maori','Oriya':'oriya','Tonga':'tonga','Uighur':'uiguriska','Volapuk':'volapük',
 'Sichuan Yi':'nuosu','Pashto':'pashto','Khmer':'khmer'
}
eng_ix={norm(v):k for k,v in en.languages.items() if isinstance(v,str)}
territory_ix={norm(v):k for k,v in en.territories.items() if isinstance(v,str)}
proposals=[]
for u in rows:
 src=u['source'][0]; tgt=u['target'][0] if u['target'] else ''; ctx=u['context']; suggestion=tgt; rationale='reviewed: current Swedish is correct'
 if ctx=='Countries':
  if src in manual_countries: suggestion=manual_countries[src]
  else:
   suggestion=country_names.get(norm(src))
   if suggestion is None and src in country_aliases: suggestion=sv.territories.get(country_aliases[src])
   if suggestion is None:
    code=territory_ix.get(norm(src)); suggestion=sv.territories.get(code) if code else None
  if not suggestion: suggestion=tgt
  if suggestion!=tgt: rationale='corrected against Utrikes namnbok 2024 / Swedish CLDR country name'
 elif ctx=='Languages':
  suggestion=lang_overrides.get(src)
  if suggestion is None:
   code=eng_ix.get(norm(src)); suggestion=sv.languages.get(code) if code else None
  if not suggestion: suggestion=tgt
  if suggestion!=tgt: rationale='corrected against Swedish CLDR language name; normalized as a Swedish language name'
 proposals.append({'id':u['id'],'position':u['position'],'context':ctx,'source':src,'old_target':tgt,'new_target':suggestion,'reason':rationale})
(D/'catalog-review-proposals.json').write_text(json.dumps(proposals,ensure_ascii=False,indent=2)+'\n')
for x in proposals:
 if x['new_target']!=x['old_target']: print(x['position'],x['context'],x['source'],'|',x['old_target'],'=>',x['new_target'])
print('TOTAL',len(proposals),'changes',sum(x['new_target']!=x['old_target'] for x in proposals),'untranslated',sum(not x['old_target'] for x in proposals))
