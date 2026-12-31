#!/usr/bin/env python3
"""Compare Ubuntu-derived drafts against their signed English source."""
import json,re,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
root=Path(__file__).parent
edits={
'python3-openapi-spec-validator':[('mot specifikationerna OpenAPI 2.0','enligt specifikationerna OpenAPI 2.0')],
'python3-openstep-plist':[('det ”gamla” OpenStep-egenskapslistaformatet','det äldre formatet för OpenStep-egenskapslistor')],
'python3-oracledb':[('ett tilläggsmodul','en tilläggsmodul'),('Oracle-klientbibliotek är INTE nödvändiga när du ansluter i ”Thin”-läge, vilket är standard, men kräver Oracle Database Server 12.1 eller senare – som ursprungligen släpptes i juli 2013.','Vid anslutning i ”Thin”-läge, som är standard, behövs inga Oracle-klientbibliotek. Läget kräver dock Oracle Database Server 12.1 eller senare, som först släpptes i juli 2013.')],
'python3-parse-type':[],
'python3-pipdeptree':[('toppnivåpaketen','paketen på toppnivå')],
'python3-popcon':[('popcon CLI','kommandoradsverktyget popcon')],
'python3-pyresample':[('svepdata (polära satelliter)','data i satelliternas bildstråk (från polära satelliter)')],
'python3-pyscreeze':[('ett enkelt, plattformsoberoende skärmdumpsmodul','en enkel, plattformsoberoende modul för skärmdumpar')],
'python3-sagenb-export':[],
'python3-sep':[('Pythonic API','Python-anpassat API'),('Denna Python-modul som omsluter','Denna Python-modul omsluter')],
'python3-simplenote':[],
'python3-skbuild':[('ett bindemedel mellan','ett gränssnitt mellan')],
'python3-sncosmo':[('sampla SN-modellparametrar givet fotometriska ljuskurvedata','sampla SN-modellparametrar utifrån fotometriska ljuskurvedata')],
'python3-speg':[('parsning av uttrycksgrammatik PEG','parsande uttrycksgrammatik (PEG)')],
'python3-sphinx-autobuild':[('live-omladdning','automatisk omladdning')],
'python3-sphinx-autodoc-typehints':[('acceptabla argumenttyper','tillåtna argumenttyper')],
'python3-sphinxcontrib.actdiag':[('blockdiagram','blockdiagram')],
'python3-sphinxcontrib.ditaa':[('sphinx-schemat','Sphinx-formatet'),('detta plugin','detta tillägg'),('ditaa och sphinx','ditaa och Sphinx')],
'python3-stemmer':[('Till exempel bör en sökning med stamform aktiverad kunna hitta ett dokument som innehåller ”cykling” givet sökfrågan ”cyklar”.','En sökning med stamning aktiverad bör exempelvis kunna hitta ett dokument som innehåller ”cycling” när sökfrågan är ”cycles”.'),('Porter-stammingsalgoritmen','Porter-algoritmen för stamning')],
}
out=[]
for r in json.loads((root/'DDTP-ubuntu-review-selection-042.json').read_text()):
 name=r['package']
 if name not in edits:continue
 parts=re.split(r'\n[ \t]*\.[ \t]*\n',r['candidate_long'].strip())
 parts=[' '.join(p.split()) for p in parts]
 for i,p in enumerate(parts):
  for a,b in edits[name]:p=p.replace(a,b)
  parts[i]=p
 long='\n .\n'.join(textwrap.fill(p,76,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in parts)
 short=r['candidate_short']
 out.append(dict(r,candidate_short=short,candidate_long=long,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(short,long),language_checked=True,second_pass_checked=True,review_stage='local_assistant_source_comparison',review_note='Compared source meaning, identifiers and paragraph structure.'))
(root/'DDTP-ubuntu-proposals-042.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Compared',len(out),'held',20-len(out))
