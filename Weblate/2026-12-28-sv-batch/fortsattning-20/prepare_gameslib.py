import pathlib,polib,re,collections
D=pathlib.Path(__file__).parent
src=polib.pofile(str(D/'live-sources/abstract-play/gameslib/source.po'))
buttons="""Pass|Passa
Declare|Deklarera
Take button|Ta knappen
Play second|Spela som tvåa
Claim draw|Begär remi
Play first|Spela först
Swap colours|Byt färg
Roll one die|Slå en tärning
Roll two dice|Slå två tärningar
One (1)|Ett (1)
Two (2)|Två (2)
Three (3)|Tre (3)
Draw|Remi
Move|Flytta
No objective swap|Byt inte mål
Swap objectives|Byt mål
Swap on board|Byt på brädet
Quick setup|Snabb uppställning
Quick setup, elephant e7|Snabb uppställning, elefant e7
Quick setup, elephant d7|Snabb uppställning, elefant d7
Tip north|Tippa norrut
Tip east|Tippa österut
Tip south|Tippa söderut
Tip west|Tippa västerut
Light, Top|Ljus, överst
Light, Bottom|Ljus, nederst
Dark, Top|Mörk, överst
Dark, Bottom|Mörk, nederst
Light, Left|Ljus, vänster
Light, Right|Ljus, höger
Dark, Left|Mörk, vänster
Dark, Right|Mörk, höger
Evens|Jämna
Odds|Udda
Play as the Attacker|Spela som angripare
Play as the Defender|Spela som försvarare
Let the opponent place the first batch|Låt motståndaren placera den första omgången
Move backward|Flytta bakåt
Move forward|Flytta framåt
Move forward left|Flytta framåt åt vänster
Move forward right|Flytta framåt åt höger
Rotate clockwise|Rotera medurs
Rotate counterclockwise|Rotera moturs
Fire laser|Skjut laser
Swing snout|Sväng nosen
Stand|Stå kvar
Retreat to reserve|Dra dig tillbaka till reserven
Retreat to…|Dra dig tillbaka till …
Eliminate defender, retreat both|Eliminera försvararen, dra tillbaka båda
Eliminate defender and support|Eliminera försvararen och stödet
Exchange attacker for defender|Byt angriparen mot försvararen
Retreat attacker|Dra tillbaka angriparen
Retreat support|Dra tillbaka stödet
Advance|Avancera
Stay|Stanna
Give up infantry|Avstå från infanteri
Give up artillery|Avstå från artilleri
Give up cavalry|Avstå från kavalleri
Play as the attacker|Spela som angripare"""
b=dict(x.split('|',1) for x in buttons.splitlines())
labels={'Board':'Bräde','Connectivity':'Anslutning','Shape':'Form','Components':'Komponenter','Mechanics':'Spelmekanik','Goal':'Mål','Family':'Spelfamilj','3D':'3D','Hexagonal':'Hexagonal','Linear':'Linjär','Other':'Övrigt','Pentagonal':'Femkantig','Rectangular':'Rektangulär','Snubsquare':'Avhuggen kvadratisk','Dynamic':'Dynamisk','Mancala':'Mancala','None':'Ingen','Circle':'Cirkel','Hexagon':'Hexagon','Pentagon':'Femhörning','Octagon':'Åttahörning','Rectangle':'Rektangel','Triangle':'Triangel','Capture':'Slag','Chess':'Schack','Move':'Förflyttning','Place':'Placera','Play':'Spela','Score':'Poäng','Setup':'Uppställning','Random':'Slump','Stack':'Stapla','Connect':'Förbind','Block':'Blockera','Group':'Grupp','Network':'Nätverk','Area Control':'Områdeskontroll','Hidden Information':'Dold information','Simultaneous':'Samtidig','Traditional':'Traditionell','Other':'Övrigt','Special':'Special','Specialized':'Specialiserad','Enclose':'Omringa','Evacuate':'Evakuera','Unify':'Förena','Convert':'Konvertera','Displace':'Förskjut','Isolate':'Isolera','Majority':'Majoritet','Race':'Kapplöpning','Share':'Dela','Sow':'Så','Merge/Split':'Slå ihop/dela','Move (Group)':'Flytta (grupp)','Move (Sow)':'Flytta (så)','Random (Play)':'Slump (spel)','Random (Setup)':'Slump (uppställning)','Random Elements':'Slumpmoment','Royal Capture':'Slå kunglig pjäs','Royal Escape':'Kunglig flykt','Score (EOG)':'Poäng (spelslut)','Score (Race)':'Poäng (kapplöpning)','Set Collection':'Samla uppsättningar','Paper & Pencil':'Papper och penna','Bear off':'Spela ut','Annihilate':'Utplåna','Arrange':'Ordna','Asymmetry':'Asymmetri','Co-Opt':'Ta över','Cripple':'Försvaga','Differentiate':'Särskilj','Breakthrough':'Genombrott','Gomoku':'Gomoku','Hex':'Hex','Oct':'Ått','Pent':'Fem','Rect':'Rekt','Snub':'Avhuggen','Tri':'Tre','Draughts':'Dam','Draughts / checkers lineage':'Damfamiljen','Viking tafl family':'Vikingataflfamiljen','Looney Pyramids':'Looney Pyramids','Piecepack':'Piecepack','Polyominoes':'Polyominoer','Dice':'Tärningar','Dominoes':'Dominobrickor','Simple':'Enkel','Program':'Program','Tafl':'Tafl','Vigil':'Vigil','Shibumi':'Shibumi','Decktet':'Decktet','F':'F','G':'G','C':'C','M':'M','O':'O','2+ Players':'2+ spelare','2+Players':'2+ spelare'}
desc={'Describes the attributes of the playing surface':'Beskriver spelytans egenskaper','The board is three dimensional':'Brädet är tredimensionellt','Describes how the cells of the board connect to each other':'Beskriver hur brädets celler är förbundna med varandra','Cells connect to each other hexagonally':'Cellerna är förbundna hexagonalt','Cells connect to each other linearly':'Cellerna är förbundna linjärt','Cells connect to each other in a unique way':'Cellerna är förbundna på ett unikt sätt','Cells connect to each other pentagonally':'Cellerna är förbundna femkantigt','Cells connect to each other orthogonally and diagonally':'Cellerna är förbundna ortogonalt och diagonalt','Cells connect to each other in a snubsquare matrix':'Cellerna är förbundna i ett avhugget kvadratiskt mönster','The board builds out dynamically':'Brädet byggs ut efter hand','The board is unique':'Brädet är unikt','Describes the shape of the board':'Beskriver brädets form','The board is shaped like a circle':'Brädet är cirkelformat','The board is shaped like a hexagon':'Brädet är sexkantigt','The board is shaped like a pentagon':'Brädet är femkantigt','The board is shaped like an octagon':'Brädet är åttakantigt','The board has a unique shape':'Brädet har en unik form','The board is shaped like a rectangle':'Brädet är rektangulärt','The board is shaped like a triangle':'Brädet är triangulärt','Describes the general game mechanics':'Beskriver spelets allmänna mekanik','The game includes simultaneous action selection':'Spelet innehåller samtidig handlingselecering'}
def cat(s):
 if s in desc:return desc[s]
 parts=re.split(r'( > |: )',s);result=[]
 for j,x in enumerate(parts):
  if j%2:result.append(x);continue
  if x in labels:result.append(labels[x]);continue
  m=re.fullmatch(r'(\d+) colours?',x)
  if m:result.append(m[1]+(' färg' if m[1]=='1' else ' färger'));continue
  m=re.fullmatch(r'Simple, (\d+) (colours?|per)',x)
  if m:result.append('Enkel, '+m[1]+(' per' if m[2]=='per' else (' färg' if m[1]=='1' else ' färger')));continue
  if x=='Simple, P&P':result.append('Enkel, papper och penna');continue
  return
 return ''.join(result)
def board(s):
 m=re.fullmatch(r'(?:(Default|Standard|Larger|Smaller|Toroidal|Randomized) )?(?:(\d+\s*[x×]\s*\d+|[Ss]ize[- ]\d+|square|hex|hexagonal|triangular|star) )?board',s)
 if not m:return
 a,b=m.groups();prefix={None:'','Default':'Standard','Standard':'Standard','Larger':'Större','Smaller':'Mindre','Toroidal':'Toroidalt','Randomized':'Slumpat'}[a]
 if b:
  b={'square':'kvadratiskt','hex':'hexagonalt','hexagonal':'hexagonalt','triangular':'triangulärt','star':'stjärnformat'}.get(b,re.sub(r'^[Ss]ize[- ](\d+)$',r'storlek \1',b))
  if re.fullmatch(r'\d+\s*[x×]\s*\d+',b):b=b.replace(' ','').replace('x','×')+'-bräde';return (prefix+' ' if prefix else '').capitalize()+b
 return ((prefix+' ' if prefix else '')+(b+' ' if b else '')+'bräde').capitalize() if not b or not b.startswith('storlek') else ((prefix+' bräde' if prefix else 'Bräde')+' av '+b)
out=polib.POFile();out.metadata={'Project-Id-Version':'Abstract Play gameslib','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for e in src:
 g=e.msgctxt.split('.')[0];t=None
 if g=='buttons':t=b.get(e.msgid)
 elif g=='categories':t=cat(e.msgid)
 elif g=='variants':t=board(e.msgid)
 if t is not None:out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
out.save(str(D/'gameslib-structured.po'));print(len(out),collections.Counter(e.msgctxt.split('.')[0] for e in out))
