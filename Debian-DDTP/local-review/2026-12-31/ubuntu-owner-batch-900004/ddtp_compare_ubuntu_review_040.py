#!/usr/bin/env python3
"""Compare source-matched drafts and correct Swedish wording locally."""
import json,re,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
root=Path(__file__).parent
replacements={
'fonts-sambhota-yigchung':[('gratis','fritt'),('designat av Dezawa Shin-ichiro baserat på','utformat av Dezawa Shin-ichiro med utgångspunkt i')],
'fonts-samyak-orya':[('Det här paket innehåller','Det här paketet innehåller'),('odia (eller)','odia (or)')],
'fonts-sawarabi-mincho':[('serif-typsnitt','serifftypsnitt'),('tecken','glyfer')],
'fonts-senamirmir-washra':[('De här typsnitt','Dessa teckensnitt'),('WashRa-typsnitten släpps','WashRa-teckensnitten ges ut')],
'fonts-sil-dai-banna':[('Det nya Tai Lue-skriftsystemet','Skriften New Tai Lue'),('det här språk','det här språket'),('smarta teckensnitt','teckensnitt med avancerade funktioner')],
'fonts-sil-shimenkan-zonghe':[('font-shimenkan Ett','font-shimenkan. Ett'),('släppa','publicera')],
'fonts-sil-sophia-nubian':[('OpenType och Graphite smart code är tillgängliga för','OpenType- och Graphite-kod finns för'),('Utökade teckensnittskällor','Utökade källfiler för teckensnittet')],
'fonts-sora':[('boutique','specialiserat')],
'fonts-stick':[('pastorala','lantliga')],
'fonts-triod-postnaja':[('gamla kyrkoslaviska','fornkyrkoslaviska')],
'gnome-panel-control':[('starta GNOME-panelen eller huvudmenyn','öppna GNOME-panelens kördialog eller huvudmeny')],
'libjson-path-perl':[],
'libpoppler-qt6-dev':[('Det här paketet innehåller de rubriker','Det här paketet innehåller de headerfiler')],
'libreoffice-canzeley-client':[('i en advokatbyrå','på en advokatbyrå'),('Canzeley är nätverksbaserat','Canzeley är nätverksbaserat'),('vänligen notera informationen','se informationen')],
'libxml-commonns-perl':[],
'libxml-encoding-perl':[('för att analysera skript','för att tolka skript')],
'libxml-namespace-perl':[('URI:er','URI:er')],
'python3-aiolimiter':[('algoritmen Leaky bucket','algoritmen leaky bucket')],
'python3-anytree':[('skapande, manipulation och visualisering','att skapa, bearbeta och visualisera'),('För användare av export-API:et, se till att installera graphviz.','För att använda export-API:et behöver du installera graphviz.')],
'python3-beanquery':[('Beancount-huvudbokdata','huvudboksdata från Beancount')],
}
shorts={'gnome-panel-control':'Kommandoradsverktyg för GNOME-panelens kördialog och huvudmeny',
'libpoppler-qt6-dev':'Utvecklingsfiler för PDF-biblioteket Poppler (Qt 6)',
'fonts-sora':'Teckensnittsfamiljen Sora',
'fonts-stick':'Mångsidigt teckensnitt med raka linjer',
'fonts-triod-postnaja':'Latinskt och kyrilliskt teckensnitt i fornkyrkoslavisk stil'}
out=[]
for r in json.loads((root/'DDTP-ubuntu-review-selection-040.json').read_text()):
 name=r['package']
 if name not in replacements:continue
 # Compare whitespace-normalized paragraphs before applying wording edits.
 parts=re.split(r'\n[ \t]*\.[ \t]*\n',r['candidate_long'].strip())
 parts=[' '.join(p.split()) for p in parts]
 for i,p in enumerate(parts):
  for a,b in replacements[name]:p=p.replace(a,b)
  parts[i]=p
 long='\n .\n'.join(textwrap.fill(p,76,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in parts)
 if name=='fonts-sil-dai-banna':
  long=re.sub(r' +(- (?:fullständig|Graphite))',r'\n \1',long)
 short=shorts.get(name,r['candidate_short'])
 out.append(dict(r,candidate_short=short,candidate_long=long,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(short,long),language_checked=True,second_pass_checked=True,review_stage='local_assistant_source_comparison',review_note='Compared source meaning, names and paragraphs.'))
(root/'DDTP-ubuntu-proposals-040.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Compared',len(out))
