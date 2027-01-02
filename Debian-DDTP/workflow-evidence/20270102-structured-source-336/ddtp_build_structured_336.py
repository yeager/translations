#!/usr/bin/env python3
"""Build source-bound structured translations for four signed descriptions."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_offline_fallback import signed_rows

DRAFTS={
 'plasma-mobile-tweaks':dict(
  source='7622c29e6d69bfc517fb58aa164f9c73895e54405fe3bbddc64d8b9413fbd510',
  short='Komponenter för bättre användarupplevelse i Plasma Mobile på pekskärmar',
  sections=[
   'Paketet plasma-mobile-tweaks innehåller rekommenderade inställningar för distributioner som levererar Plasma Mobile som standard.',
   {'intro':'Några viktiga ändringar är:',
    'bullets':['Inställning av standardpaketet för utseende och känsla',
     'Inställning av maliit-keyboard som standardtangentbord',
     'Hindrande av att vissa onödiga program visas i programlistan']}]),
 'libcommons-configuration-java':dict(
  source='21a67b9ed54751fb12472413af2ef63363f4ec690425e51a877a12b22e3678df',
  short='Java-bibliotek med ett generellt konfigurationsgränssnitt',
  sections=[
   {'intro':'Commons Configuration tillhandahåller ett generellt konfigurationsgränssnitt som gör det möjligt för ett program att läsa konfigurationsdata från en mängd olika källor:',
    'bullets':['Egenskapsfiler','XML-dokument','INI-filer för Windows','Egenskapslistfiler (.plist)',
     'JNDI','JDBC-datakällor','Systemegenskaper','Appletparametrar','Servletparametrar'],
    'tail':'Ytterligare källor för konfigurationsparametrar kan skapas med hjälp av anpassade konfigurationsobjekt.'}]),
 'python3-uhashring':dict(
  source='71c0ba92eedf9c4253160bc26c30e99aee9c1d284b41648b0f6605a55d2fecb2',
  short='Komplett Python-bibliotek för konsekvent hashning med ketama-kompatibilitet',
  sections=[
   'Uhashring implementerar konsekvent hashning i ren Python.',
   'Konsekvent hashning används främst i distribuerade system, cacheminnen och databaser för att undvika att kopplingarna mellan nycklar och noder ändras helt när en nod läggs till eller tas bort från ringen (som kallas continuum i libketama). Mer information finns i avsnittet *literature*.',
   {'intro':'Denna fullständiga implementation erbjuder:',
    'bullets':['Många praktiska metoder för att använda din konsekventa hashring i verkliga program.',
     'Enkel integration med andra bibliotek som memcache genom monkey patching.',
     'Fullständig ketama-kompatibilitet om du behöver det.',
     'Alla funktioner som saknas i Python-bindningen till C-biblioteket libketama, som inte ens finns på PyPI, för ketama-användare.',
     'Möjlighet att använda egna vikt- och hashfunktioner om du inte behöver ketama-kompatibilitet.',
     'Instansbaserad användning så att du kan använda ditt objekt för den konsekventa hashringen direkt i koden (se avancerad användning).',
     'Tester av implementationen, nyckelfördelningen och ketama-kompatibiliteten.']},
   'Vikt per nod stöds också och påverkar nodernas fördelning på ringen.']),
 'python3-wsme':dict(
  source='21f431483e2453fef00f8a71606f5c216001354b6de217caf7887b8f80ae413d',
  short='Web Services Made Easy: webbtjänster med flera protokoll (Python 3.x)',
  sections=[
   'Web Service Made Easy (WSME) förenklar utvecklingen av REST-webbtjänster genom enkel men kraftfull typhantering som gör det onödigt att hantera begäran och svarsobjekten direkt.',
   'WSME kan fungera fristående eller ovanpå ditt föredragna Python-ramverk för webben, även mikroramverk. Då kan du använda ditt föredragna sätt att dirigera REST-begäranden och samtidigt de flesta funktioner i WSME som bygger på typsystemet, såsom:',
   {'intro':'','bullets':['Alternativa protokoll, däribland sådana som stöder batchanrop',
    'Enkel dokumentation genom ett Sphinx-tillägg']},
   'WSME skrevs ursprungligen om från TGWebServices med fokus på utbyggbarhet, ramverksoberoende och bättre typhantering.',
   'Detta paket tillhandahåller Python 3.x-modulen.'])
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
 with Path('DDTP-structured-reviewed-336.json').open('w') as out:
  json.dump(drafts,out,ensure_ascii=False,indent=2);out.write('\n')
 print('Prepared',len(drafts),'source-bound drafts')
if __name__=='__main__':main()
