"""Use the installed svlang checkers in-process for repeated DDTP analyses.

The report fields follow svlang's JSON check command. No translation is changed.
"""
import json
import subprocess
import sys
from functools import lru_cache

@lru_cache(maxsize=1)
def checkers():
    if '/usr/share/svlang' not in sys.path:
        sys.path.insert(0,'/usr/share/svlang')
    from svlang.checkers.frequency import SwedishFrequency
    from svlang.checkers.naturalness import SwedishNaturalness
    from svlang.checkers.svengelska import SvengelskaChecker
    from svlang.checkers.skrivregler import SkrivreglerChecker
    return SwedishFrequency(),SwedishNaturalness(),SvengelskaChecker(),SkrivreglerChecker()

def report(text):
    try:
        frequency,naturalness,anglicisms,writing=checkers()
    except ImportError:
        # Keep the installed command usable on installations with a different layout.
        run=subprocess.run(['svlang','--json','check','--text',text],text=True,
                           capture_output=True,timeout=30)
        if run.returncode not in (0,1):
            raise RuntimeError('svlang: '+run.stderr[:300])
        return json.loads(run.stdout)
    rare=frequency.analyze_text(text,threshold=0.7)
    natural=naturalness.analyze(text)
    english=anglicisms.check(text)
    rules=writing.check(text)
    return dict(file=None,naturalness_score=natural.score,
        rare_words=[dict(word=w.word,score=w.frequency_score,rank=w.rank) for w in rare],
        naturalness_issues=[dict(category=i.category,description=i.description,severity=i.severity)
                            for i in natural.issues],
        anglicisms=[dict(word=a.word,suggestion=a.suggestion) for a in english],
        writing_issues=[dict(rule=i.rule,word=i.word,suggestion=i.suggestion,line=i.line) for i in rules],
        statistics=dict(sentence_count=natural.sentence_count,avg_sentence_length=natural.avg_sentence_length,
                        passive_ratio=natural.passive_ratio,rare_word_count=len(rare),
                        anglicism_count=len(english),writing_issue_count=len(rules)))
