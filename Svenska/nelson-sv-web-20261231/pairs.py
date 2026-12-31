import re
def translate(s):
 m=re.fullmatch(r'Wrong size for (?:arguments? )?(#[0-9]+)(?: and (#[0-9]+))?: (Same size|Same number of rows|Same number of columns|2D matrix) expected\.',s)
 if m:
  arg=m[1]+(' och '+m[2] if m[2] else '')
  val={'Same size':'samma storlek','Same number of rows':'samma antal rader','Same number of columns':'samma antal kolumner','2D matrix':'en tvådimensionell matris'}[m[3]]
  return f'Fel storlek för argument {arg}. Förväntat: {val}.'
 m=re.fullmatch(r'Wrong size for (#[0-9]+) argument\. \[a, b\] expected\.',s)
 if m:return f'Fel storlek för argument {m[1]}. [a, b] förväntades.'
 return None
