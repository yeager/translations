import re
def translate(s):
 m=re.fullmatch(r'(LAPACK_[a-z0-9_]+) error code: %d\.',s)
 if m:return f'Felkod från {m[1]}: %d.'
 m=re.fullmatch(r'(LAPACKE_[a-z0-9_]+) error\.',s)
 if m:return f'Fel i {m[1]}.'
 return None
