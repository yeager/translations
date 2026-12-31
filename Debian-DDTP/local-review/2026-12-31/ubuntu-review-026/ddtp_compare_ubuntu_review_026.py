#!/usr/bin/env python3
"""Dedicated review of cyarray literal markup and lists."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
root=Path(__file__).resolve().parent
r=next(r for r in json.loads((root/'DDTP-ubuntu-review-selection-025.json').read_text()) if r['package']=='python3-cyarray')
def wrap(s):
 return textwrap.fill(s,76,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
parts=[
 wrap('Paketet cyarray tillhandahåller en snabb, typad Cython-array med ändringsbar storlek.'),
 wrap('För närvarande finns följande arrayer: ++IntArray, UIntArray, LongArray, FloatArray, DoubleArray++.'),
 ' Alla arrayer stöder följande operationer:\n .\n  - åtkomst genom indexering\n  - åtkomst via en get/set-funktion\n  - ändring av arrayens storlek\n  - tillägg av värden i slutet av arrayen\n  - reservering av utrymme för framtida tillägg\n  - åtkomst till interna data via en NumPy-array',
 wrap('När du skriver Cython-kod är denna array användbar eftersom den ger tillgång till den underliggande pekaren till data. Om du till exempel använder en ++FloatArray++ och läser dess ++data++-attribut får du en ++float*++.'),
 wrap('Varje array ger också tillgång till sina data via en NumPy-array med funktionen ++get_npy_array++. Den returnerade NumPy-arrayen kan användas som andra NumPy-arrayer med följande begränsningar:'),
 '  - arrayens storlek får inte ändras\n  - referenser till arrayen bör inte behållas\n  - inga utsnitt av arrayen får skapas',
 wrap('NumPy-arrayen får däremot kopieras och användas på valfritt sätt.')
]
s='Snabb, typad Cython-array med ändringsbar storlek'
l='\n .\n'.join(parts).replace('++',chr(96)*2)
note='Restore source literal identifiers and operation lists; distinguish arrays from matrices.'
r.update(candidate_short=s,candidate_long=l,previous_sha256=r['candidate_sha256'],candidate_sha256=sha(s,l),language_checked=True,review_note=note)
for name,rows in [('DDTP-ubuntu-proposals-026.json',[r]),('DDTP-ubuntu-equivalent-026.json',[])]:
 (root/name).write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
