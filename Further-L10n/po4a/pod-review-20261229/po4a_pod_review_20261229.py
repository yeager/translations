from pathlib import Path
import re,polib,json
root=Path(__file__).resolve().parent
p=polib.pofile(str(root/'po4a-followup-20261229/po4a-doc-sv.po'))
def normalize(s):
 s=re.sub(r'([BICLFES])-\s*<',r'\1<',s)
 s=s.replace('E<lt>-','E<lt>').replace('E<gt> -','E<gt>').replace('E<gt>-','E<gt>')
 s=s.replace('B<{PO4A-end}> en','C<{PO4A-end}> och').replace('C<{PO4A-end}> en','C<{PO4A-end}> och')
 s=s.replace('CWE<lt>textE<gt>','C<W<text>>') if False else s
 s=re.sub(r'([BICLF])<([^<>]+)>\s+-(?=\w)',r'\2',s) if False else s
 s=re.sub(r'([BICLF])<([^<>]+)> (?:en|t)(?=\b)',r'\1<\2>',s)
 s=re.sub(r'([BICLF])<([^<>]+)> -(?=\w)',r'\1<\2>-',s)
 s=s.replace(' -filerna','-filerna').replace(' -modulen','-modulen').replace(' -taggen','-taggen').replace(' -blocket','-blocket').replace(' -miljön','-miljön').replace(' -flaggan','-flaggan').replace(' -parameter','-parameter').replace(' -gettext-verktygen','-gettext-verktygen').replace(' -attribut','-attribut').replace(' -inställningssträngen','-inställningssträngen')
 s=re.sub(r'([BICLF])<([^<>]+)>erna',r'\1<\2>-posterna',s)
 s=s.replace('B<po4a> en','B<po4a>').replace('B<diff> en','verktyget B<diff>').replace('B<FAQ> en','avsnittet B<FAQ>').replace('C<position> en','positionen C<position>').replace('C<endboundary> en','värdet C<endboundary>').replace('I<mode> en','I<mode>').replace('C<--wrapcol> en','C<--wrapcol>')
 s=s.replace('Stämpel-filerna','Stämpelfilerna').replace('B<after> om den raden','efter den raden med läget B<after>').replace('B<translated> sdokumentet','det översatta dokumentet (B<translated>)').replace('och och liknande','och liknande').replace('E<gt>taggen','E<gt> taggen').replace('E<gt> -taggen','E<gt>-taggen')
 return s
if __name__=='__main__':
 for e in p:
  if not e.obsolete and re.search(r'[BICLFES]-\s*<',e.msgstr):
   t=normalize(e.msgstr)
   print(repr(t[:180]))
