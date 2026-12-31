import re
noun={
 'scalar':'skalär','a scalar':'skalär','integer':'heltal','an integer':'heltal','integer value':'heltal',
 'a positive integer':'positivt heltal','positive integer':'positivt heltal','scalar integer value':'heltalsskalär',
 'a scalar or vector':'skalär eller vektor','a scalar':'skalär','a vector':'vektor','a column vector':'kolonnvektor',
 'a row vector':'radvektor','a square matrix':'kvadratisk matris','a matrix':'matris','a 2d matrix':'tvådimensionell matris',
 'a cell array':'cellmatris','a cell or string array':'cell- eller strängmatris','a cell of string':'cell med strängar',
 'a struct':'struktur','a structure':'struktur','a function handle':'funktionshandtag','a valid handle':'giltigt handtag',
 'a string':'sträng','a single string':'enda sträng','a string scalar':'skalär sträng','a text scalar':'textskalär',
 'a character vector':'teckenvektor','a character vector of row characters':'radvektor med tecken',
 'a scalar string or row vector of characters':'skalär sträng eller radvektor med tecken',
 'a date character vector or a string':'teckenvektor med datum eller en sträng','an axes object':'axelobjekt',
 'real':'reellt','numeric':'numeriskt','logical':'logiskt','single or double':'single eller double',
 'a real value':'reellt värde','a real scalar':'reell skalär','a real positive integers':'positiva reella heltal',
 'a character vector, a string or scalar numerica value':'teckenvektor, sträng eller numerisk skalär',
 'a valid message identifier':'giltig meddelandeidentifierare','a valid variable name':'giltigt variabelnamn',
 'a valid build configuration value':'giltigt konfigurationsvärde för bygget',
 'a valid c_flags configuration value':'giltigt konfigurationsvärde för c_flags',
 'a valid colormap':'giltig färgkarta','an absolute path':'absolut sökväg','an existing filename':'befintligt filnamn',
 'a cell of existing filenames':'cell med befintliga filnamn','an numeric matrix':'numerisk matris',
 'an numeric 2-d matrix':'tvådimensionell numerisk matris','an row vector':'radvektor',
 'a valid git url or local directory':'giltig Git-URL eller lokal katalog','an .m filename extension':'filändelsen .m',
 'a real integer value scalar':'reell heltalsskalär','a valid icon or mode':'giltig ikon eller läge',
 'a valid mode':'giltigt läge','a finite scalar integer value':'ändligt skalärt heltal',
 'scalar integer value':'heltalsskalär','a finite vector of integer values':'ändlig vektor med heltal',
 'an existing .xml documentation file':'befintlig XML-dokumentationsfil',
}
objects={
 'file format':'filformat','file extension':'filändelse','file version':'filversion','file mode':'filläge',
 'file identifier':'filidentifierare','file id':'fil-ID','filename':'filnamn','directory':'katalog',
 'encoding':'kodning','dimensions':'dimensioner','dimension position':'dimensionsposition',
 'delimiter type':'avgränsartyp','delimiter dimensions':'avgränsardimensioner','dictionary':'ordbok',
 'colormap':'färgkarta','parameter name':'parameternamn','argument type':'argumenttyp','data type':'datatyp',
 'data class':'dataklass','conversion':'konvertering','python object':'Python-objekt','graphics object':'grafikobjekt',
 'figure handle':'figurreferens','figure id':'figur-ID','anonymous function':'anonym funktion',
 'linespec string':'LineSpec-sträng','input struct':'indatastruktur','edgecolor parameter':'EdgeColor-parameter',
 'bitsperSample value':'BitsPerSample-värde','backgroundpool handle':'backgroundPool-handtag',
 'figure':'figur','argument':'argument','parameter':'parameter','color format or size mismatch':'färgformat eller storlek',
 'color name or short name':'färgnamn eller kortnamn','column indexing':'kolumnindexering',
 'column subscript type':'typ av kolumnindex','communicator':'kommunikator','date format':'datumformat',
 'date/time format':'datum- eller tidsformat','delimiter':'avgränsare','figure id':'figur-ID',
 'input arguments':'indataargument','output arguments':'utdataargument','matrix type':'matristyp',
 'data format':'dataformat','file image format':'bildfilformat','operator type':'operatortyp',
 'brace indexing format':'format för klammerindexering','parenthese indexing format':'format för parentesindexering',
}
objects={k.lower():v for k,v in objects.items()}
def tr(k):
 m=re.fullmatch(r'(First|Second|Third|Fourth)( input)? argument must be (.+?)\.?',k)
 if m:
  n={'First':'Första','Second':'Andra','Third':'Tredje','Fourth':'Fjärde'}[m[1]]
  v=noun.get(m[3].lower())
  if v:return f'{n} {"indataargumentet" if m[2] else "argumentet"} måste vara: {v}.'
 m=re.fullmatch(r'(?:A|An) (.+?) expected([.!]?)',k)
 if m:
  v=noun.get((k.split(' expected')[0]).lower()) or noun.get(m[1].lower())
  if v:return f'Förväntat: {v}{m[2] or "."}'
 m=re.fullmatch(r'(Invalid|Unsupported) (.+?)\.',k)
 if m:
  v=objects.get(m[2].lower())
  if v:
   return ('Ogiltigt eller felaktigt värde för: ' if m[1]=='Invalid' else 'Stöds inte: ')+v+'.'
 m=re.fullmatch(r'Wrong (type|size|value) for (?:input )?(?:argument |)(#\d+|%\w+)(?: argument)?[.:,]?\s*(.+?) expected\.?',k,re.I)
 if m:
  v=noun.get(m[3].lower())
  if not v:
   q=m[3]
   if re.fullmatch(r"(?:'[^']+'(?:, | or )?)+",q) or re.fullmatch(r'(?:u?int\d+|double|single|logical|MPI_Comm)',q,re.I):v=q
  if v:return f'Fel {dict(type="typ",size="storlek",value="värde")[m[1].lower()]} för argument {m[2]}. Förväntat: {v}.'
 m=re.fullmatch(r'Wrong size for (?:input )?arguments? (#\d+) and (#\d+)\.',k,re.I)
 if m:return f'Fel storlek på argument {m[1]} och {m[2]}.'
 m=re.fullmatch(r'Wrong size for arguments (#\d+) and (#\d+): (Same (?:number of rows|number of columns|size)) expected\.',k)
 if m:
  v=noun.get(m[3].lower())
  if v:return f'Fel storlek på argument {m[1]} och {m[2]}. Förväntat: {v}.'
 m=re.fullmatch(r'Value must be (greater than or equal to|less than or equal to|greater than|less than) (.+?)\.',k)
 if m:
  op={'greater than':'större än','less than':'mindre än','greater than or equal to':'större än eller lika med','less than or equal to':'mindre än eller lika med'}[m[1]]
  v='det jämförda värdet' if m[2]=='compared value' else m[2]
  return f'Värdet måste vara {op} {v}.'
 return None

from pathlib import Path
terms_expected={}
for line in (Path(__file__).parent/'expected.tsv').read_text().splitlines():
 if '|' in line:
  a,b=line.split('|',1);terms_expected[a.lower()]=b
def expected_rule(k):
 m=re.fullmatch(r'(.+?) expected([.!:]?)',k,re.I)
 if not m:return None
 phrase=m[1];p=phrase.lower()
 for prefix in ('a ','an '):
  if p.startswith(prefix):p=p[len(prefix):];break
 value=terms_expected.get(p)
 if value is not None:return 'Förväntat: '+value+(m[2] or '.') 
 # Literal options are part of the program interface and must not be translated.
 m2=re.fullmatch(r"""((?:['"][^'"]+['"])(?:(?:,\s*| or )(?:['"][^'"]+['"]))*?)(?: (option|argument|method|class|type|scope|value|parameter))?""",phrase,re.I)
 if m2:
  label={'option':'alternativ','argument':'argument','method':'metod','class':'klass','type':'typ','scope':'räckvidd','value':'värde','parameter':'parameter'}.get((m2[2] or '').lower(),'värde')
  return ('Förväntad ' if label in ('klass','typ','räckvidd','metod','parameter') else 'Förväntat ')+label+': '+re.sub(r'\bor\b','eller',m2[1])+(m[2] or '.')
 m2=re.fullmatch(r'(vector|matrix) (\d+x\d+)',phrase,re.I)
 if m2:return 'Förväntat: '+{'vector':'vektor','matrix':'matris'}[m2[1].lower()]+' '+m2[2]+(m[2] or '.')
 return None
