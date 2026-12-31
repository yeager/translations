import re
def translate(s):
 m=re.fullmatch(r'Unsupported type in ([A-Za-z][A-Za-z0-9_]*(?: \([a-z ]+\))?)(\.)?',s)
 if m:return f'Typen stöds inte i {m[1]}'+(m[2] or '')
 return None
