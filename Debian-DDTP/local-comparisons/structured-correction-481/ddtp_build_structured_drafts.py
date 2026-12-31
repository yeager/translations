#!/usr/bin/env python3
"""Build advisory translations of two source-pinned list descriptions."""
import json
import textwrap
from pathlib import Path
from ddtp_offline_fallback import signed_rows
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues

ROOT=Path(__file__).resolve().parent
DRAFTS={
 'libteamdctl0':dict(
  source='80ae32c126cc09d336d0e1895b3c7718856a5f76b5c5c6e437982a73d5ea5d91',
  short='Bibliotek för kommunikation med processen `teamd`',
  paragraphs=[
   'libteamdctl är ett bibliotek för kommunikation med processen `teamd` via D-Bus, en Unix-sockel eller zeromq. Det används av verktyget `teamdctl`.',
   'Libteam tillhandahåller en mekanism för att gruppera flera nätverksgränssnitt (NIC:ar, portar) på OSI-lager 2 (datalänkslagret) till ett enda virtuellt nätverksgränssnitt (NIC). Processen kallas bland annat kanalbindning, Ethernet-bindning, kanalgruppering eller länkaggregation. Detta är redan implementerat i Linuxkärnan av bindningsdrivrutinen, men till skillnad från den har libteam i användarutrymmet följande ytterligare funktioner:'],
  bullets=['Lastbalansering för stöd för LACP','Länkövervakning med NS/NA (IPV6)',
   'Portprioriteringar och kvarhållning av portval (utökning av alternativet "primary")',
   'Separat inställning av länkövervakning för varje port'],
  tail='Libteam kräver Linuxkärna 3.3 eller senare.'),
 'libhunspell-1.7-0':dict(
  source='8159d553269174e30c015aa5d13adfac47e4454de1992ee053569e2069851d60',
  short='Bibliotek för stavningskontroll och morfologisk analys (delat bibliotek)',
  paragraphs=[
   'Hunspell är ett bibliotek och ett program för stavningskontroll och morfologisk analys, utformade för språk med rik morfologi och komplexa ordsammansättningar eller teckenkodning. Det bygger på MySpell och har ett Ispell-liknande terminalgränssnitt som använder Curses, ett Ispell-rörgränssnitt och en OpenOffice.org UNO-modul.',
   'Huvudfunktioner:'],
  bullets=['Unicode-stöd (de första 65535 Unicode-tecknen)',
   'Morfologisk analys (i eget item-and-arrangement-format)',
   'Högst 65535 affixklasser och borttagning av affix i två steg (för agglutinerande språk som azerbajdzjanska, baskiska, estniska, finska, ungerska och turkiska)',
   'Stöd för komplexa sammansättningar (till exempel ungerska och tyska)',
   'Stöd för språkspecifika algoritmer (till exempel hantering av azerbajdzjanskt och turkiskt prickat i eller tyskt skarpt s)',
   'Hantering av villkorliga affix, cirkumfix, fogem, förbjudna ord, pseudorötter och homonymer'],
  tail='Paketet innehåller det delade biblioteket.')
}

def build(row,config):
 if (row['source_sha256']!=config['source']
     or sha(row['original_short'],row['original_long'])!=config['source']):
  raise ValueError('Source revision changed')
 wrap=lambda s:textwrap.fill(s,79,initial_indent=' ',subsequent_indent=' ',
                              break_long_words=False,break_on_hyphens=False)
 def bullet_text(bullets):
  return '\n'.join(textwrap.fill(s,79,initial_indent='  - ',subsequent_indent='    ',
                        break_long_words=False,break_on_hyphens=False) for s in bullets)
 if 'sections' in config:
  parts=[]
  for section in config['sections']:
   if isinstance(section,str):parts.append(wrap(section))
   else:
    intro=wrap(section['intro'])
    parts.append((intro+'\n' if intro else '')+bullet_text(section['bullets']))
 else:
  parts=[wrap(p) for p in config['paragraphs']]
  parts[-1]+='\n'+bullet_text(config['bullets'])
  if config.get('tail'):parts.append(wrap(config['tail']))
 target='\n .\n'.join(parts)
 if structure_issues(row['original_long'],target):raise ValueError('List structure differs')
 return dict(row,local_short=config['short'],local_paragraphs=parts,
  structured_candidate_long=target,structured_source_sha256=config['source'],
  structured_candidate_sha256=sha(config['short'],target),advisory_only=True)

def main():
 rows={r['package']:r for r in signed_rows(ROOT)}
 result=[build(rows[n],c) for n,c in DRAFTS.items()]
 with (ROOT/'DDTP-review-workbench-fallback-list-reviewed-477.json').open('x') as f:
  json.dump(result,f,ensure_ascii=False,indent=2);f.write('\n')
 print('Prepared',len(result),'structured advisory drafts')
if __name__=='__main__':main()
