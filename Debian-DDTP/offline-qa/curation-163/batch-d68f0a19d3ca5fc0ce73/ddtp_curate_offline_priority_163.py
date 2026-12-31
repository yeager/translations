#!/usr/bin/env python3
"""Correct eleven source-compared drafts, then run all local QA tools."""
import hashlib
import json
import subprocess
import sys
import textwrap
import time
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'texlive-games': '822e787eb3e98aeda1e7c17d7e53f08be2d6c57ca77c7ebdf35181da561b65b8'}  # gitleaks:allow - public source SHA256
TEXT = {'texlive-games': ['TeX Live – typsättning av spel', ['Makron och inställningar för typsättning av olika spel, däribland schack.', 'Detta paket innehåller följande CTAN-paket:', 'bartel-chess-fonts – En uppsättning teckensnitt för schackdiagram', 'cardgame – Typsätt egna spelkort för utskrift', 'carom-billiards – Miljö för att typsätta kommenterade franska biljardbord', 'chess – Teckensnitt för typsättning av schackbräden', 'chess-problem-diagrams – Paket för typsättning av diagram med schackproblem', 'chessboard – Skriv ut schackbräden', 'chessfss – Paket för hantering av schackteckensnitt', 'chinesechess – Typsätt kinesiskt schack med l3draw', 'combgames-tikz – TikZ-bräden för kombinatoriska spel', 'crossword – Typsätt korsord', 'crosswrd – Makron för typsättning av korsord', 'customdice – Enkla kommandon för att rita anpassningsbara tärningar', 'egameps – LaTeX-paket för typsättning av extensiva spel', 'eigo – Omfattande verktyg för att skapa diagram över Go-spel (Weiqi/Baduk) i LaTeX', 'game-icons – Använd ikoner och märken från game-icons.net i LaTeX', 'gamebook – Typsätt spelböcker och andra interaktiva romaner', 'gamebooklib – Makron för sättning av numrerade poster i blandad ordning', 'go – Teckensnitt och makron för typsättning av Go-spel', 'hanoi – Tornet i Hanoi i TeX', 'havannah – Diagram över brädpositioner i Havannah och Hex', 'hexboard – För att rita Hex-bräden och spel', 'hexgame – Tillhandahåller en miljö för att rita ett Hex-spelbräde', 'hmtrump – Beskriv kortspel', 'horoscop – Skapa astrologiska diagram i LaTeX', 'integramme – Typsätt trappformade logikrutsproblem (eller zebrapussel)', 'jeuxcartes – Makron för att infoga spelkort', 'jigsaw – Rita pusselbitar med TikZ', 'labyrinth – Rita labyrinter och lösningsvägar', 'logicpuzzle – Typsätt logikproblem baserade på rutnät', 'magicthegathering – LaTeX-paket för typsättning av Magic: The Gathering', 'mahjong – Typsätt mahjongbrickor med MPSZ-notation', 'mahjonggame', 'mathador – LaTeX-kommandon för det franska spelet Mathador', 'maze – Skapa slumpmässiga labyrinter', 'multi-sudoku – Skapa och anpassa sudokurutnät i olika storlekar', 'musikui – Skapa enkelt aritmetiska återställningspussel', 'nimsticks – Rita stickor för Nim med flera högar', 'onedown – Typsätt bridgediagram', 'othello – Modifiering av ett Go-paket för att skapa Othello-bräden', 'othelloboard – Typsätt Othello-diagram (Reversi) i valfri storlek med kommentarer', 'pas-crosswords – Skapa korsordsrutnät med TikZ', 'pgf-go – Rita diagram över och kommentera Go-spel', 'playcards – En enkel mall för att rita spelkort', 'psgo – Typsätt Go-diagram med PSTricks', 'quizztex – Skapa frågesporter som i TV-program', 'realtranspose – Det ”riktiga” sättet att transponera en matris', 'reverxii – Spela Reversi i TeX', 'rouequestions – Rita ett ”frågehjul” (roue de questions)', 'rpgicons – Ikoner för rollspel vid spelbord', 'rubik – Dokumentera Rubiks kubs konfigurationer och rotationsföljder', 'schwalbe-chess – Typsätt den tyska schacktidskriften ”Die Schwalbe”', 'scrabble – Kommandon för Scrabble-bräden', 'sgame – LaTeX-stil för typsättning av strategispel', 'skak – Teckensnitt och makron för typsättning av schackspel', 'skaknew – Schackteckensnitten från skak omarbetade i Adobe Type 1', 'soup – Skapa ordsökningar i bokstavssoppa', 'sudoku – Skapa sudokurutor', 'sudokubundle – En uppsättning paket för sudoku', 'tangramtikz – Tangrampussel med TikZ', 'thematicpuzzle – Horisontella banderoller i pusselstil', 'tictactoe – Rita luffarschack', 'tikz-catan – Rita lägen på spelbrädet i Settlers of Catan med TikZ', 'tikz-triminos – Skapa triminos med TikZ', 'trivialpursuit – Infoga brädspelet Trivial Pursuit', 'twoxtwogame – Visualisera spel i normalform med 2 × 2 rutor', 'wargame – Ett LaTeX-paket för att förbereda krigsspel med hexagoner och brickor', 'weiqi – Använd LaTeX3 för att typsätta Weiqi (Go)', 'wordle – Skapa Wordle-rutnät', 'xq – Stöd för att skriva om xiangqi', 'xskak – Ett tillägg till skak för typsättning av schackspel']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
  revised = dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release))
 if not selected:
  return
 rows=[r[3] for r in selected]
 token=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    print(name,'QA rejected',flush=True)
    continue
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
