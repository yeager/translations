import re
def translate(s):
 m=re.fullmatch(r"an expression after ('[^']*')",s)
 if m:return 'ett uttryck efter '+m[1]
 m=re.fullmatch(r"Undefined function '([^']+)' for input arguments of type",s)
 if m:return f"Odefinierad funktion '{m[1]}' för indataargument av typen"
 m=re.fullmatch(r"Second input to function '([^']+)' must be (a scalar|a real or scalar value)\.",s)
 if m:
  typ={'a scalar':'en skalär','a real or scalar value':'ett reellt eller skalärt värde'}[m[2]]
  return f"Det andra indataargumentet till funktionen '{m[1]}' måste vara {typ}."
 m=re.fullmatch(r'Lexical error(.*)',s)
 if m:
  tail=m[1]
  n=re.fullmatch(r" (.+?) at line (.+?) of file (.+)",tail)
  if n:return f"Lexikalt fel {n[1]} på rad {n[2]} i fil {n[3]}"
  return 'Lexikalt fel'+tail
 d={
 'Size mismatch on arguments to ':'Storlekskonflikt mellan argumenten till ',
 'Size mismatch on arguments to arithmetic operator':'Storlekskonflikt mellan argumenten till den aritmetiska operatorn',
 'Size mismatch on arguments to power (^) operator.':'Storlekskonflikt mellan argumenten till potensoperatorn (^).',
 'Size mismatch on arguments.':'Storlekskonflikt mellan argumenten.',
 'Size mismatch on input arguments':'Storlekskonflikt mellan indataargumenten',
 'The number of feedback inputs and outputs are not equal.':'Antalet återkopplingsingångar och -utgångar är inte lika.',
 'The number of outputs should match the number of inputs.':'Antalet utgångar bör motsvara antalet ingångar.',
 'The number of spacing values do not match.':'Antalet avståndsvärden stämmer inte överens.',
 'At least one input argument must be scalar.':'Minst ett indataargument måste vara skalärt.',
 'At least one dimension of length 3 expected.':'Minst en dimension med längden 3 förväntades.',
 'Assertion failed: expected and computed values are different.':'Villkoret uppfylldes inte. Det förväntade och det beräknade värdet skiljer sig åt.',
 'Assertion failed: expected and computed values are too different.':'Villkoret uppfylldes inte. Skillnaden mellan det förväntade och det beräknade värdet är för stor.',
 }
 if s in d:return d[s]
 m=re.fullmatch(r'The number of rows in matrices ([A-Z]) and ([A-Z]) must be equal\.',s)
 if m:return f'Antalet rader i matriserna {m[1]} och {m[2]} måste vara lika.'
 return None
