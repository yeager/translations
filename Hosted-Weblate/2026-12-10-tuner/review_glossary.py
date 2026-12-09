import json
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'glossary.live.json').read_text())
T={
 'Audio':'Ljud',
 'Era':'Årtionde',
 'Station Search':'Stationssökning',
 'Starred':'Favoritmarkerad',
 'Starred by You':'Favoritmarkerade av dig',
 'Starred Stations':'Favoritmarkerade stationer',
 'All Time':'Genom tiderna',
 'Talk, News, Sport':'Prat, nyheter, sport',
 'Favicon':'Favikon',
 'Stream Metadata':'Strömmetadata',
 'Eras':'Årtionden',
 'Player':'Spelare',
 'Hearted':'Hjärtmarkerade',
 'Internet Radio Player':'Internetradiospelare',
 'AudioVideo':'Ljud och video',
 'MusicBrainz':'MusicBrainz',
 'Share stream URI':'Dela strömmens URI'
}
notes={
 'Audio':'Standardiserad till svensk motsvarighet för ljudkategori.',
 'Era':'I musik-/radiokategorin avser ordet ett årtionde.',
 'Station Search':'Översatt; appens motsvarande sträng använder samma term.',
 'Starred':'Synkroniserad med appens favoritmarkeringsterminologi.',
 'Starred by You':'Synkroniserad med appens Favoritmarkerade av dig.',
 'Starred Stations':'Synkroniserad med appens favoritmarkerade stationer.',
 'All Time':'Synkroniserad med appens Genom tiderna.',
 'Talk, News, Sport':'Synkroniserad med appens Prat, nyheter, sport.',
 'Favicon':'Svensk term favikon.',
 'Stream Metadata':'Sammansatt svensk term för metadata om strömmen.',
 'Eras':'Synkroniserad med appens befintliga översättning Årtionden.',
 'Player':'Allmän uppspelningsfunktion, inte videospelare.',
 'Hearted':'Synkroniserad med appens Hjärtmarkerade.',
 'Internet Radio Player':'Översatt sammansättning.',
 'AudioVideo':'Svensk samordnad kategori.',
 'MusicBrainz':'Produkt-/egennamn ska bevaras; tidigare måltext var tom.',
 'Share stream URI':'Synkroniserad med appens Dela strömmens URI.'
}
changes=[]
for u in rows:
 s=u['source'][0]; old=u['target'][0] if u['target'] else ''
 new=T.get(s,old)
 changes.append({'id':u['id'],'position':u['position'],'source':s,'old_target':old,'new_target':new,
  'reason':notes.get(s,'line reviewed; current Swedish confirmed')})
(D/'glossary-review.json').write_text(json.dumps({'component':'glossary','language':'sv','rows_reviewed':len(rows),'rows':changes},ensure_ascii=False,indent=2)+'\n')
for x in changes:
 if x['old_target']!=x['new_target']: print(x['position'],x['source'],repr(x['old_target']),'->',repr(x['new_target']))
print('reviewed',len(changes),'changes',sum(x['old_target']!=x['new_target'] for x in changes))
