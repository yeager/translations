#!/usr/bin/env python3
"""Build source-bound structured translations for four signed descriptions."""
import json
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
from ddtp_offline_fallback import signed_rows

DRAFTS={
 'libstb-dev':dict(source='e697e28ba542f3ebdc5f498e42e40b39de68cb1d220683888efd05e405114fed',
  short='Enfilsbibliotek för bild- och ljudbehandling i C/C++ – utvecklingshuvudfiler',
  sections=[
   'libstb är en uppsättning enfilsbibliotek för C/C++. Filerna är dubbellicensierade under public domain och MIT-licensen.',
   {'intro':'Följande moduler ingår:',
    'bullets':[
     'stb_vorbis.c: avkodar Ogg Vorbis-filer från fil eller minne till signerade 16-bitarsvärden eller flyttal',
     'stb_image.h: läser och avkodar bilder från fil eller minne i formaten JPG, PNG, TGA, BMP, PSD, GIF, HDR och PIC',
     'stb_truetype.h: tolkar, avkodar och rasteriserar tecken från TrueType-teckensnitt',
     'stb_image_write.h: skriver bilder till disk i formaten PNG, TGA och BMP',
     'stb_image_resize.h: ändrar storlek på bilder med god kvalitet',
     'stb_rect_pack.h: enkel packning av rektanglar med god kvalitet',
     'stb_sprintf.h: snabb sprintf och snprintf för C/C++',
     'stretchy_buffer.h: typsäker dynamisk buffert för C, ungefär som vector<>; kompileras inte som C++',
     'stb_textedit.h: kärnan i en textredigerare för exempelvis spel, med egen implementation',
     'stb_voxel_render.h: Minecraft-liknande voxelrenderingsmotor med många fler funktioner',
     'stb_dxt.h: Fabian ”ryg” Giesens DXT-komprimerare i realtid',
     'stb_perlin.h: reviderat Perlin-brus med 3D-indata och 1D-utdata',
     'stb_easy_font.h: enkel och snabb bitmappsteckensnittslösning för att visa text på skärmen',
     'stb_tilemap_editor.h: inbäddningsbar redigerare för plattkartor',
     'stb_herringbone_wang_tile.h: generator för fiskbensmönstrade Wang-plattor',
     'stb_c_lexer.h: förenklar skrivandet av parsrar för C-liknande språk',
     'stb_divide.h: användbarare 32-bitars moduloberäkning, till exempel euklidisk division',
     'stb_connected_components.h: beräknar stegvis nåbarhet på rutnät',
     'stb.h: hjälpfunktioner för C, till största delen överflödiga i C++; huvudsakligen författarens eget bruk',
     'stb_leakcheck.h: enkel kontroll av minnesläckor vid malloc/free']},
   'Detta paket innehåller utvecklingsfilerna.'])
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
 with Path('DDTP-structured-reviewed-342.json').open('w') as out:
  json.dump(drafts,out,ensure_ascii=False,indent=2);out.write('\n')
 print('Prepared',len(drafts),'source-bound drafts')
if __name__=='__main__':main()
