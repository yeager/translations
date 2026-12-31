import re
def translate(s):
 m=re.fullmatch(r'(Eigen_[A-Za-z0-9_]+)( advanced)? not yet implemented\.',s)
 if m:
  return f'{m[1]} har ännu inte implementerats'+(' för avancerad användning' if m[2] else '')+'.'
 return None
