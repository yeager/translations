from pathlib import Path
import yaml,json
p=Path(__file__).parent
en={
 'download_godot_4':'Download the latest version of Godot 4',
 'whats_new':"See what's new in Godot",
 'human_diaspora':"Screenshot from the game 'Human Diaspora'",
 'penguin_festival':"Screenshot from the game 'Penguin Festival'",
 'foundation_logo':'Godot Foundation logo',
}
sv={
 'download_godot_4':'Hämta den senaste versionen av Godot 4',
 'whats_new':'Se vad som är nytt i Godot',
 'human_diaspora':"Skärmbild från spelet 'Human Diaspora'",
 'penguin_festival':"Skärmbild från spelet 'Penguin Festival'",
 'foundation_logo':'Godot Foundations logotyp',
}
for lang,values in [('en',en),('sv',sv)]:
 s=(p/f'base-{lang}.yml').read_text()
 assert s.count('\nhome:\n')==1
 block='  accessibility:\n'+''.join('    '+k+': '+json.dumps(v,ensure_ascii=False)+'\n' for k,v in values.items())
 s=s.replace('\nhome:\n','\nhome:\n'+block,1)
 assert yaml.safe_load(s)['home']['accessibility']==values
 (p/f'{lang}.yml').write_text(s)
h=(p/'base-home.html').read_text()
changes={
 'title="Download the latest version of Godot 4"':'title="{% t home.accessibility.download_godot_4 %}"',
 'title="See what\'s new in Godot"':'title="{% t home.accessibility.whats_new %}"',
 'title="Screenshot from the game \'Human Diaspora\'"':'title="{% t home.accessibility.human_diaspora %}"',
 'title="Screenshot from the game \'Penguin Festival\'"':'title="{% t home.accessibility.penguin_festival %}"',
 'alt="Godot Foundation logo"':'alt="{% t home.accessibility.foundation_logo %}"',
}
for old,new in changes.items():
 assert h.count(old)==1,old
 h=h.replace(old,new)
(p/'home.html').write_text(h)
(p/'changes.json').write_text(json.dumps({k:{'en':en[k],'sv':sv[k]} for k in en},ensure_ascii=False,indent=2)+'\n')
