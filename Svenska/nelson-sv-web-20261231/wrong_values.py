import re
def translate(s):
 m=re.fullmatch(r'Wrong value for (#[0-9]+) argument\. (cell|double|int16|int32|int64|int8|single|string|struct|uint16|uint32|uint64|uint8)',s)
 if m:return f'Fel värde för argument {m[1]}. Typen är {m[2]}.'
 return None
