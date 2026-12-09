import json, urllib.request
from pathlib import Path
b=Path(__file__).parent
S=json.loads((b/'ampache-live-strings.json').read_text())
T=json.loads((b/'ampache-live-translations.json').read_text())
seen={x['order'] for x in json.loads((b/'ampache-review.json').read_text())}
ts={x['id'].rsplit(':l:',1)[0]:x for x in T}
M={
1887:('Uppdateringsdatum','Kompakt svensk etikett för datumfältet.'),
1888:('Bildbredd','Korrekt svensk sammansättning.'),
1889:('Bildhöjd','Korrekt svensk sammansättning.'),
1890:('Nyligen tillagda','Etiketten avser nyligen tillagda poster.'),
1891:('Dubbletter av albumspår','Avser duplicerade spår på album.'),
1892:('Dubbletter av MusicBrainz-utgåvegrupp','Bevarar produktnamnet och använder etablerad term utgåvegrupp.'),
1893:('MusicBrainz','Produktnamnet ska behållas.'),
1894:('MusicBrainz-ID (artist)','Svensk etikett och gemen substantiv.'),
1895:('MusicBrainz-ID (låt)','Song översätts konsekvent med låt.'),
1896:('Artistdata','Korrekt sammansättning.'),
1897:('Albumtitel','Korrekt sammansättning.'),
1898:('Antal album','Naturlig fältetikett.'),
1899:('Mitt betyg (album)','Gemen kategori.'),
1903:('MusicBrainz-ID (album)','Produktnamn och kategori bevaras.'),
1907:('Offentlig','Svenskt statusord.'),
1908:('Privat','Korrekt statusord.'),
1909:('Antal avsnitt','Korrekt fältetikett.'),
1910:('Överhoppad','Status/egenskap för spår som hoppats över.'),
1911:('Väntande','Naturlig statusetikett.'),
1912:('Slutförd','Naturlig statusetikett.'),
1913:('Mitt betyg (podd)','Använder etablerad svensk term podd.'),
1914:('Mitt betyg (poddavsnitt)','Använder konsekvent podd och avsnitt.'),
1915:('Mina favoritpoddar','Naturlig svensk plural.'),
1916:('Mina favoritpoddavsnitt','Naturlig svensk sammansättning.'),
1917:('Popularitetspoäng för podd','Bevarar betydelsen och använder podd.'),
1918:('Popularitetspoäng för poddavsnitt','Bevarar betydelsen och använder podd.'),
1919:('Valfri sökbar text','Kort och idiomatisk filteretikett.'),
1920:('Favoriter (album)','Gemen kategorinamn.'),
1921:('Favoriter (artist)','Gemen kategorinamn.'),
1922:('Annan användare (album)','Kort kategorietikett.'),
1923:('Annan användare (artist)','Kort kategorietikett.'),
1924:('Förhållandet mellan uppspelningar och överhoppningar','Återger båda statistiska värdena tydligt.'),
1925:('Album som jag har spelat','Undviker felaktig kongruens i den korta etiketten.'),
1926:('Albumgenre','Korrekt svensk sammansättning.'),
1927:('Artistgenre','Korrekt svensk sammansättning.'),
1928:('Ingen musiklicens','Korrekt boolesk filteretikett.'),
1929:('Nyligen uppdaterade','Etiketten avser nyligen uppdaterade poster.'),
1930:('Album utan tillhörande spår','Uttrycker vad orphaned betyder i Ampache-katalogen.'),
1931:('Antal artister','Naturligare än den tidigare kalkeringen.'),
1932:('Antal videor','Naturlig fältetikett.'),
1933:('Aktiv HTTPQ-instans','Svensk ordföljd; produktförkortningen bevaras.'),
1934:('Instansnamn','Korrekt sammansättning.'),
1935:('Värdnamn','Etablerad svensk term.'),
1936:('Port','Korrekt teknisk term.'),
1937:('Stoppad','Korrekt status.'),
1938:('Pausad','Korrekt status.'),
1939:('Aktiv MPD-instans','Svensk ordföljd; förkortningen bevaras.'),
1940:('Aktiv UPnP-instans','Svensk ordföljd; förkortningen bevaras.'),
1941:('URL','Teknisk förkortning lämnas oförändrad.'),
1942:('Aktiv VLC-instans','Svensk ordföljd; produktförkortningen bevaras.'),
}
tok=next(l.split('=',1)[1] for l in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if l.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
review=[];receipt=[]
for src in S:
 a=src['attributes']; n=a['appearance_order']
 if n in seen or n not in M: continue
 target,comment=M[n]; baseid=src['id']; old=(ts.get(baseid,{}).get('attributes',{}).get('strings') or {}).get('other',''); rowid=baseid+':l:sv_SE'; verified=(target==old); status=None; rb=None
 if target!=old:
  url='https://rest.api.transifex.com/resource_translations/'+rowid
  payload={'data':{'id':rowid,'type':'resource_translations','attributes':{'strings':{'other':target}}}}
  req=urllib.request.Request(url,data=json.dumps(payload,ensure_ascii=False).encode(),headers=h,method='PATCH')
  try:
   with urllib.request.urlopen(req) as f: status=f.status
  except Exception as e: status=getattr(e,'code',None); print('PATCH error',n,status)
  with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+tok,'Accept':'application/vnd.api+json'})) as f: rb=json.load(f)['data']
  verified=(rb.get('attributes',{}).get('strings',{}).get('other')==target)
  receipt.append({'order':n,'row_id':rowid,'before':{'other':old},'target':{'other':target},'status':status,'readback':rb,'verified':verified,'reviewed':rb['attributes'].get('reviewed',False),'finalized':rb['attributes'].get('finalized',False)})
 review.append({'order':n,'id':rowid,'source':a['strings'].get('other',''),'target_before':old,'target_after':target,'comment':comment,'manual_reviewed':True,'api_verified':verified})
 print(n,'changed' if target!=old else 'confirmed',verified)
if len(review)!=50: raise SystemExit(f'Expected 50 rows, got {len(review)}')
(b/'ampache-batch51-review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(b/'ampache-batch51-receipt.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(review),'changed',len(receipt),'verified',sum(x['verified'] for x in receipt))
