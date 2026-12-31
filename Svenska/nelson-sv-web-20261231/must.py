import re

subjects = {
 'input':'Indata', 'inputs':'Indata', 'value':'Värdet', 'values':'Värdena',
 'angle':'Vinkeln', 'audio data':'Ljuddata', 'color':'Färgen',
 'color vector':'Färgvektorn', 'dimension argument':'Dimensionsargumentet',
 'argument':'Argumentet', 'callback value':'Återanropsvärdet',
 'date field':'Datumfältet', 'all names':'Alla namn',
 'all input arguments':'Alla indataargument', 'all inputs':'Alla indata',
 'environment names':'Miljönamnen',
}
predicates = {
 'a finite value':'ett ändligt värde', 'finite':'ändligt',
 'a numeric scalar':'en numerisk skalär', 'a positive integer scalar':'en positiv heltalsskalär',
 'a valid function_handle':'ett giltigt function_handle',
 'a valid option':'ett giltigt alternativ', 'a vector or a square matrix':'en vektor eller en kvadratisk matris',
 'a string':'en sträng', 'a character vector':'en teckenvektor',
 'a character vector or string scalar':'en teckenvektor eller en skalär sträng',
 'a string scalar':'en skalär sträng', 'a scalar':'en skalär',
 'tables':'tabeller', 'unique':'unika', 'a square numeric matrix':'en kvadratisk numerisk matris',
}
def translate_must(s):
 m=re.fullmatch(r'(.+?) must be (.+?)\.',s,re.I)
 if not m:return None
 subject,pred=m[1].lower(),m[2].lower()
 label=subjects.get(subject)
 if not label and re.fullmatch(r'[A-Z][A-Z0-9_]*',m[1]):label=m[1]
 if not label:
  n=re.fullmatch(r'argument (#\d+)',m[1],re.I)
  if n:label='Argument '+n[1]
 if not label:return None
 value=predicates.get(pred)
 if value is None:return None
 if pred in ('finite','unique') and label not in ('Alla namn',):
  return None
 verb='vara' if not label.startswith('Alla ') and label not in ('Indata','Ljuddata','Miljönamnen','Värdena') else 'vara'
 return f'{label} måste {verb} {value}.'
