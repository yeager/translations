#!/usr/bin/env python3
"""Build source-bound structured translations for four signed descriptions."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_offline_fallback import signed_rows

DRAFTS={
 'fonts-migmix':dict(source='adb54cf5b13eb6a617ed9321abba69031f47ec49da6bd9fb949053410eee6109',
  short='Japanskt teckensnitt av hög kvalitet baserat på M+ och IPA',
  sections=[
   'Teckensnitten MigMix och Migu bygger på M+ och kompletteras med teckensnitt från IPA. De tillhandahåller den japanska standardteckenuppsättningen samt tecken från JIS X 0212:1990 och JIS X 0213:2000.',
   {'intro':'Detta paket tillhandahåller följande teckensnitt:',
    'bullets':['Proportionella: Migu 1P, Migu 1C, MigMix 1P, MigMix 2P','Fast bredd: Migu 1M, Migu 2M, MigMix 1M, MigMix 2M']}]),
 'python3-pyavm':dict(source='0c3794ec13f19f75fd18e8497a51c7eecb903d6134dad94337d56a537f060e4c',
  short='Python 3-modul för standarden Astronomy Visualization Metadata',
  sections=[
   'PyAVM är en modul för att representera, läsa och skriva metadata enligt standarden Astronomy Visualization Metadata (AVM). Med pyavm kan du:',
   {'intro':'','bullets':['Analysera AVM-metadata från en befintlig bild.','Hämta och ange metadata.','Skapa ett AVM-objekt från grunden.','Konvertera till ett WCS-objekt.','Initiera från ett FITS-huvud.','Initiera från ett WCS-objekt.']},
   'Detta är Python 3-versionen av paketet.']),
 'python3-cykhash':dict(source='078d5137d04fcc9b06a972dce6ee87e3247ac7922c2aaef71e20439aca26e9d2',
  short='Cython-gränssnitt för khash-mängder och -tabeller med snabb isin och unique',
  sections=[
   'Cykhash är ett Cython-gränssnitt för khash-mängder och -tabeller som ger effektiva implementationer av isin och unique.',
   {'intro':'','bullets':[
    'Gör funktionerna i khash tillgängliga i Python och Cython och kan användas direkt med numpy eller pandas.',
    'NumPy saknar begreppet hashmängd. Det problemet löses med effektiva implementationer av unique och isin som använder mindre minne och är snabbare än pandas motsvarigheter.',
    'Pythons mängder och ordböcker använder mycket minne. För vissa datatyper kan minnesåtgången minskas med en faktor på 4–8 genom att använda khash.']}]),
 'python3-libtiff':dict(source='cf6e4c5adc49c48a5e98ef562a1a55359e7d5e51c560ea330b42563f1c294bab',
  short='Python-gränssnitt till libtiff med ctypes (Python 3)',
  sections=[
   'PyLibTiff är ett paket som tillhandahåller följande:',
   {'intro':'','bullets':[
    'Ett gränssnitt till libtiff-biblioteket med hjälp av ctypes.',
    'En modul i ren Python för att läsa och skriva TIFF- och LSM-filer. Bilderna läses som numpy.memmap-objekt, vilket gör det möjligt att öppna bilder som annars inte skulle få plats i datorns RAM-minne.']},
   'Det finns många Python-paket, till exempel PIL och FreeImagePy, som stöder läsning och skrivning av TIFF-filer. Projektet PyLibTiff startades för att ge ett effektivt och direkt sätt att läsa och skriva TIFF-filer med libtiff utan att behöva installera onödiga paket eller bibliotek. Modulen i ren Python skapades för att läsa ”trasiga” TIFF-filer, till exempel LSM-filer som på vissa ställen tolkar TIFF-taggar annorlunda än vad TIFF-specifikationen anger. LibTIFF skulle helt enkelt inte kunna läsa sådana filer. Dessutom är modulen i ren Python mer minneseffektiv eftersom arrayerna returneras som minnesavbildningar. Stöd för komprimerade filer har ännu inte implementerats.',
   'Varning: pylibtiff stöder för närvarande läsning och skrivning av bilder som lagras i TIFF-remsor. Korrigeringar för stöd för TIFF-bilder med rutor välkomnas.',
   'Detta paket innehåller PyLibTiff för Python 3.'])
}

def build(row,config):
 if row['source_sha256'] != config['source'] or sha(row['original_short'],row['original_long']) != config['source']:
  raise ValueError('Source revision changed')
 def wrap(t):
  return textwrap.fill(t,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
 parts=[]
 for section in config['sections']:
  if isinstance(section,str):
   parts.append(wrap(section))
   continue
  lines=[wrap(section['intro'])] if section['intro'] else []
  lines += [textwrap.fill(t,79,initial_indent='  - ',subsequent_indent='    ',break_long_words=False,break_on_hyphens=False) for t in section['bullets']]
  if section.get('tail'):lines.append(wrap(section['tail']))
  parts.append('\n'.join(lines))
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
 with Path('DDTP-structured-reviewed-338.json').open('w') as out:
  json.dump(drafts,out,ensure_ascii=False,indent=2);out.write('\n')
 print('Prepared',len(drafts),'source-bound drafts')
if __name__=='__main__':main()
