#!/usr/bin/env python3
"""Build source-bound structured translations for four signed descriptions."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_offline_fallback import signed_rows

FEATURES=[
 (0,'Skrivet i Rust med minnessäkerhet'),
 (0,'Mycket snabbt tack vare mer eller mindre avancerade algoritmer och multitrådning'),
 (0,'Fritt med öppen källkod och utan annonser'),
 (0,'Plattformsoberoende med stöd för Linux, Windows och macOS'),
 (0,'Stöd för cacheminne så att andra och senare genomsökningar blir mycket snabbare än den första'),
 (0,'CLI-gränssnitt för enkel automatisering'),
 (0,'GUI-gränssnitt som använder moderna GTK 3 och liknar FSlint'),
 (0,'Omfattande sökalternativ för att ange absoluta sökvägar till kataloger som ska ingå eller uteslutas, tillåtna filändelser och objekt som ska uteslutas med jokertecknet *'),
 (0,'Flera verktyg:'),
 (1,'Dubbletter – hittar dubbletter utifrån filnamn, storlek, hashvärde och hashvärdet för den första 1 MB stora delen'),
 (1,'Tomma mappar – hittar tomma mappar med en avancerad algoritm'),
 (1,'Stora filer – hittar det angivna antalet största filer på en viss plats'),
 (1,'Tomma filer – söker efter tomma filer på enheten'),
 (1,'Tillfälliga filer – hittar tillfälliga filer'),
 (1,'Liknande bilder – hittar bilder som inte är exakt likadana (olika upplösning, vattenstämplar)'),
 (1,'Nollfyllda filer – hittar filer som är fyllda med nollor och vanligen är skadade'),
 (1,'Samma musik – söker efter musik med samma artist, album med mera'),
 (1,'Ogiltiga symboliska länkar – visar länkar till filer eller kataloger som inte finns'),
 (1,'Trasiga filer – hittar filer med ogiltig filändelse eller filer som är skadade')]
DRAFTS={
 'czkawka-gui':('ddd93f050dc45b97c638016b88951c16be38c9eaeff736af4ab5a7c65ae4d1e8','Multifunktionellt program för dubbletter, tomma mappar och liknande bilder (GUI)'),
 'czkawka-cli':('213f93e0ff42e873faf63955f9beed0ee3a71189daab5cbb662791fa7ca0bdbb','Multifunktionellt program för dubbletter, tomma mappar och liknande bilder (CLI)')}

def build(row,config):
 source,short=config
 config=dict(source=source,short=short)

 if row['source_sha256'] != config['source'] or sha(row['original_short'],row['original_long']) != config['source']:
  raise ValueError('Source revision changed')
 def wrap(t):
  return textwrap.fill(t,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
 intro=wrap('Czkawka (uttalas tch-kav-ka, hicka) är ett enkelt, snabbt och fritt program för att ta bort onödiga filer från datorn.')
 lines=[wrap('Funktioner:')]
 for level,text in FEATURES:
  prefix='  - ' if level==0 else '    - '
  lines.append(textwrap.fill(text,79,initial_indent=prefix,subsequent_indent=' '*(len(prefix)),break_long_words=False,break_on_hyphens=False))
 parts=[intro,'\n'.join(lines)]
 target='\n .\n'.join(parts)
 problems=structure_issues(row['original_long'],target)
 if problems:raise ValueError((row['package'],problems))
 return dict(row,local_short=config['short'],local_paragraphs=parts,
  structured_candidate_long=target,structured_source_sha256=config['source'],
  structured_candidate_sha256=sha(config['short'],target),advisory_only=True)

def main():
 rows={r['package']:r for r in signed_rows(Path.cwd()) if r['package'] in DRAFTS}
 drafts=[]
 for name,config in DRAFTS.items():
  row=build(rows[name],config)
  row.update(candidate_short=row['local_short'],candidate_long=row['structured_candidate_long'])
  drafts.append(row)
 with Path('DDTP-structured-reviewed-341.json').open('w') as out:
  json.dump(drafts,out,ensure_ascii=False,indent=2);out.write('\n')
 print('Prepared',len(drafts),'source-bound drafts')
if __name__=='__main__':main()
