#!/usr/bin/env python3
"""Source comparison of the selected Ubuntu drafts."""
import json, textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
R=Path(__file__).resolve().parent
def wrap(s):
 return textwrap.fill(s,76,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def write(name,obj):
 (R/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
fix={
 'gnome-kiosk': ('Mutter-baserad kompositionshanterare för kiosker',None,'Clarify display server and avoid translating docks as physical stations.'),
 'libqt6sql6-psql': (None,None,'Correct package grammar and Qt plugin wording.'),
 'python3-argparse-manpage': ('Skapa manualsidor automatiskt från argparse',None,'Use the established term manualsida.'),
 'python3-freezegun': ('Python 3-bibliotek för att simulera datetime-modulen vid enhetstestning',None,'Correct time independence, which was reversed in the draft.'),
 'python3-pgzero': ('Ramverk för spelprogrammering med minimal uppstartskod (Python 3)',None,'Translate boilerplate as initial code and retain educational purpose.'),
 'python3-urwidtrees': ('API för widgetträd i Urwid',None,'Restore separate design goals and clarify class separation.'),
 'python3-xyzservices': ('Leverantörer av XYZ-kartplattor',None,'Clarify map tiles and grammatical agreement.'),
 'fonts-unikurdweb': ('Gratis kurdiskt typsnitt, Unikurd Web',None,'Clarify short description and preserve font name.'),
 'fonts-vollkorn': (None,None,'Describe font weights and italic variants accurately.'),
 'gnome-desktop-testing': ('Testkörare för installerade GNOME-tester',None,'Correct runner and preserve distinction between installed and build-time tests.'),
 'python3-flasgger': ('Extrahera Swagger-specifikationer från ett Flask-projekt',None,'Preserve product capitalization and clarify validation against the schema.'),
}
hold={'python3-openbabel','python3-tsk','python3-gattlib','python3-electrum-aionostr','python3-flaskext.wtf'}
rows=json.loads((R/'DDTP-ubuntu-review-selection-014.json').read_text())
proposals=[]; equivalent=[]
for r in rows:
 n=r['package'];s=r['candidate_short'];l=r['candidate_long']
 if n in hold:
  r.update(comparison='held',comparison_note='Outside this batch’s ordinary software documentation scope.')
  continue
 if n not in fix:
  r.update(comparison='equivalent',comparison_note='Source meaning and technical names preserved.')
  equivalent.append(dict(r,language_checked=True,review_note=r['comparison_note']))
  continue
 short,_,note=fix[n];s=short or s
 if n=='gnome-kiosk':
  l=l.replace('en mycket minimal Wayland-skärmserver och kompositör samt','en mycket enkel Wayland-skärmserver och kompositionshanterare samt').replace('Xorg-kompositör','en kompositions- och fönsterhanterare för Xorg').replace('instrumentpaneler eller dockningsstationer','programfält eller dockor')
  l='\n .\n'.join(wrap(' '.join(p.split())) for p in l.split('\n .\n'))
 elif n=='libqt6sql6-psql':
  l=l.replace('Det här paket innehåller PostgreSQL-plugin för Qt 6.','Det här paketet innehåller insticksmodulen för PostgreSQL i Qt 6.')
 elif n=='python3-argparse-manpage':
  l=wrap('Skapa en manualsida automatiskt från ett ArgumentParser-objekt så att den motsvarar den automatiskt genererade utmatningen från --help.')
 elif n=='python3-freezegun':
  l=l.replace('deterministiska och tidsberoende','deterministiska och tidsoberoende')
 elif n=='python3-pgzero':
  l=l.replace('Pygame API','Pygames API')
 elif n=='python3-urwidtrees':
  l=(wrap('Detta är ett API för widgetbehållare i verktygslådan urwid. Det använder MVC och gör det möjligt att bygga träd av widgetar. Målen för utformningen är:')+'\n .\n'
   +'  * Tydlig åtskillnad mellan klasser som definierar, dekorerar och\n'
   +'    visar widgetträd.\n'
   +'  * Representation av träd genom lokala operationer på nodpositioner.\n'
   +'  * En lättanvänd standardimplementation för enkla träd.\n'
   +'  * Hopfällningar betraktas som dekoration.\n .\n'
   +' Detta paket är avsett för Python 3.')
 elif n=='python3-xyzservices':
  l=(wrap('Ett lättviktigt bibliotek som tillhandahåller ett arkiv med tillgängliga XYZ-tjänster som erbjuder rasterbaserade kartplattor. Arkivet tillhandahålls via ett Python-API och som en komprimerad JSON-fil.')+'\n .\n'
   +wrap('XYZ-kartplattor kan användas som bakgrund för kartor för att ge nödvändig rumslig kontext. xyzservices erbjuder specifikationer för många kartplattetjänster och lättanvända verktyg för att integrera dem i interaktiva eller statiska kartor.'))
 elif n=='fonts-vollkorn':
  l=wrap('Det här är ett typsnitt för brödtext med tecken för många europeiska språk. Det finns i normal, medium, halvfet och fet stil samt i kursiva varianter.')
 elif n=='gnome-desktop-testing':
  l=(wrap('Testköraren för GNOME-skrivbordet erbjuder en miljö för att köra installerade GNOME-tester.')+'\n .\n'+wrap('Dessa tester är användbara för att verifiera funktionaliteten hos installerad och paketerad programvara. De kompletterar tester som körs vid bygget (”make check”) och kan exempelvis köras från en DEP-8-autopkgtest-testsvit för regressionstestning.'))
 elif n=='python3-flasgger':
  l=l.replace('validera om data som tas emot som POST, PUT, PATCH är giltiga mot schemat som','kontrollera om data som tas emot med POST, PUT eller PATCH följer schemat som')
  l=l.replace('MethodViews med docstring som','MethodViews med docstring som')
 r.update(comparison='needs_correction',comparison_note=note)
 proposals.append(dict(r,candidate_short=s,candidate_long=l,previous_sha256=r['candidate_sha256'],
  candidate_sha256=sha(s,l),language_checked=True,review_note=note))
write('DDTP-ubuntu-comparisons-014.json',rows)
write('DDTP-ubuntu-proposals-014.json',proposals)
write('DDTP-ubuntu-equivalent-014.json',equivalent)
print('Corrected',len(proposals),'retained',len(equivalent),'held',len(hold))
