import yaml,pathlib
root=pathlib.Path('/tmp/helixscreen-source-review-20261229')
en=yaml.safe_load((root/'translations/en.yml').read_text())
old=yaml.safe_load(pathlib.Path('helixscreen-sv-local-draft.yml').read_text())['translations']
new={'Send':'Skicka','Wait {} seconds before sending another debug bundle.':'Vänta {} sekunder innan du skickar ett nytt felsökningspaket.','A debug bundle is already being sent.':'Ett felsökningspaket skickas redan.','Send a debug bundle to help find out why?':'Skicka ett felsökningspaket för att hjälpa till att ta reda på varför?','Your screen froze':'Skärmen låste sig'}
assert set(en['translations'])-set(old)==set(new)
old.update(new)
out={'locale':'sv','translations':{k:old[k] for k in en['translations']}}
pathlib.Path('helixscreen-sv-upstream-draft.yml').write_text(yaml.safe_dump(out,allow_unicode=True,sort_keys=False,width=1000000))
tmp=pathlib.Path('/tmp/helixscreen-translation-check');tmp.mkdir(exist_ok=True)
(tmp/'en.yml').write_text((root/'translations/en.yml').read_text())
(tmp/'sv.yml').write_text(pathlib.Path('helixscreen-sv-upstream-draft.yml').read_text())
assert yaml.safe_load((tmp/'sv.yml').read_text())==out
