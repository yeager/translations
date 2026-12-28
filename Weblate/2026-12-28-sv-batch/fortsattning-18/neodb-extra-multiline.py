import pathlib,json
D=pathlib.Path(__file__).parent
d={2117:'\n              %(site_name)s utvecklas tack vare samarbete och bidrag från användare som du. Läs våra <a href="/pages/rules">regler</a> och <a href="%(support_link)s">kontakta oss</a> gärna om du har frågor eller återkoppling.\n        ',1968:'\n              Matchade %(local)s lokalt, %(external)s externt, %(unmatched)s utan matchning av %(total)s rader.\n            '}
(D/'neodb-extra-multiline.json').write_text(json.dumps(d,ensure_ascii=False,indent=2))
