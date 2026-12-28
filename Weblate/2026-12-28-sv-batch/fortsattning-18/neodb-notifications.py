import pathlib,polib,json
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/neodb/neodb/source.po'))
d={
1596:'\n\nOm du inte avsåg att registrera dig eller logga in kan du ignorera det här meddelandet. Om du är orolig för kontots säkerhet kan du ändra e-postadressen som är kopplad till kontot eller kontakta oss.',
1598:'Använd den här koden för att verifiera din e-postadress {email}\n\n{code}',
1599:'Använd den här koden för att logga in som {email}\n\n{code}',
1601:'Inget konto är ännu registrerat med den här e-postadressen: {email}\n\nOm du redan har ett konto loggar du bara in och lägger till adressen på kontot.\n\nOm du vill registrera ett nytt konto med adressen använder du den här verifieringskoden: {code}',
1694:'Hitta och markera böcker, filmer, poddar eller spel, <a href="%(import_url)s">importera dina uppgifter</a> från Goodreads, Letterboxd eller Douban och följ andra %(site_name)s-användare på fediversum, så visas era senaste aktiviteter här.'
}
for i in list(range(1662,1669))+list(range(1672,1679))+list(range(1680,1687)):
 s=src[i].msgid
 for a,b in [('boosted your ','delade din '),('liked your ','gillade din '),('replied to your ','svarade på din '),('article ','artikel '),('collection ','samling '),('comment on ','kommentar till '),('note on ','anteckning om '),('rating on ','betyg på '),('review ','recension '),(' on <a ',' om <a '),('mark on ','markering av ')]:
  s=s.replace(a,b)
 if 'ditt ' not in s:s=s.replace('din betyg','ditt betyg').replace('din objekt','ditt objekt')
 s=s.replace('din mark om ', 'din markering av ')
 d[i]=s
(D/'neodb-notifications.json').write_text(json.dumps(d,ensure_ascii=False,indent=2))
