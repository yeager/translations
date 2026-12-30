"""Locally compared libstb description."""
from ddtp_source_comparisons_446 import wrap,bullets
REVIEW={
 'libstb0t64':('Enfilsbibliotek för bild- och ljudbearbetning för C/C++',
  wrap('libstb är en uppsättning enfilsbibliotek för C/C++. Filerna är dubbelt licensierade under public domain och MIT-licensen.')+
  '\n .\n'+wrap('Följande moduler ingår:')+'\n'+bullets([
   'stb_vorbis.c: avkoda ogg vorbis-filer från fil eller minne till signerad float/16-bit-utdata',
   'stb_image.h: läs in och avkoda bilder från fil eller minne i JPG, PNG, TGA, BMP, PSD, GIF, HDR och PIC',
   'stb_truetype.h: tolka, avkoda och rasterisera tecken från truetype-typsnitt',
   'stb_image_write.h: skriv bilder till disk i PNG, TGA och BMP',
   'stb_image_resize.h: ändra bildstorlek med god kvalitet',
   'stb_rect_pack.h: packa enkla 2D-rektanglar',
   'stb_sprintf.h: snabb sprintf och snprintf för C/C++',
   'stretchy_buffer.h: typsäker dynamisk array för C (ungefär som vector<>), fungerar inte som C++',
   'stb_textedit.h: kärnan i en textredigerare för exempelvis spel där man implementerar den från grunden',
   'stb_voxel_render.h: renderingsmotor för Minecraft-liknande voxlar med många fler funktioner',
   'stb_dxt.h: Fabian ”ryg” Giesens DXT-komprimerare för realtid',
   'stb_perlin.h: reviderat Perlin-brus (3D-indata, 1D-utdata)',
   'stb_easy_font.h: enkel bitmappningstyp för utskrift av bildrutehastighet med mera',
   'stb_tilemap_editor.h: inbäddningsbar redigerare för plattkartor',
   'stb_herringbone_wang_tile.h: generator för fiskbensmönstrade Wang-plattor',
   'stb_c_lexer.h: förenkla skrivandet av parsrar för C-liknande språk',
   'stb_divide.h: mer användbar 32-bitars modulo, exempelvis ”euklidisk division”',
   'stb_connected_components.h: beräkna nåbarhet på rutnät stegvis',
   'stb.h: hjälpfunktioner för C, till stor del överflödiga i C++; författarens egna hjälpverktyg',
   'stb_leakcheck.h: enkel kontroll av minnesläckor för malloc/free'
  ],'*'))
}
