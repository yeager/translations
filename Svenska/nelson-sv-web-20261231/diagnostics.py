import re
from extra import noun
types={
 'cell of strings':'cell med strängar','function handle':'funktionshandtag',
 'graphics object':'grafikobjekt','handle':'handtag','string':'sträng','scalar':'skalär',
 'double':'double','single':'single','sparse double':'gles double-matris','sparse':'gles matris',
 'sparse logical':'gles logisk matris','2d matrix':'tvådimensionell matris',
 'dllib scalar handle':'skalärt dllib-handtag','weboptions':'weboptions',
 'scalar integer value':'heltalsskalär','valid file id':'giltigt fil-ID',
 'valid warning struct':'giltig varningsstruktur','positive value':'positivt värde',
 'image or filename':'bild eller filnamn','integer':'heltal',
 'numeric value':'numeriskt värde','cell or string':'cell eller sträng',
}
def translate(s):
 m=re.fullmatch(r'Wrong (type|size|value) for (argument(?:s)? )?(#(?:\d+|%\w+))(?: argument)?[.:,] ?(.+?)\.?',s,re.I)
 if m:
  kind,_,number,tail=m.groups()
  label={'type':'typ','size':'storlek','value':'värde'}[kind.lower()]
  t=re.fullmatch(r'(.+?) expected',tail,re.I)
  if t:
   phrase=t[1].lower().removeprefix('a ').removeprefix('an ')
   val=types.get(phrase)
   if val:return f'Fel {label} för argument {number}. Förväntat: {val}.'
  if tail.lower()=='invalid size':return f'Fel {label} för argument {number}. Ogiltig storlek.'
 m=re.fullmatch(r'Conversion to logical from (.+?) is not possible\.',s,re.I)
 if m:return f"Det går inte att konvertera från typen '{m[1]}' till ett logiskt värde."
 if s=='Conversion to logical with NaN is not possible.':
  return 'Det går inte att konvertera NaN till ett logiskt värde.'
 m=re.fullmatch(r"Inputs to function '([^']+)' must be (numeric or logical|real)\.",s)
 if m:
  return f"Indata till funktionen '{m[1]}' måste vara "+{'numeric or logical':'numeriska eller logiska','real':'reella'}[m[2]]+'.'
 m=re.fullmatch(r'Assertion failed: expected (.+?) and computed (.+?) values are different\.',s)
 if m:return f'Villkoret uppfylldes inte. Det förväntade värdet {m[1]} skiljer sig från det beräknade värdet {m[2].strip()}.'
 return None
