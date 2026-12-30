#!/usr/bin/env python3
"""Advisory svlang and hunspell-sv report for locally reviewed DDTP batches."""
import argparse
import datetime
import hashlib
import json
import subprocess
from pathlib import Path

ROOT=Path(__file__).parent
DICT=ROOT/'hunspell-sv-kallkod'/'sv_SE'

def sha(text):return hashlib.sha256(text.encode('utf-8')).hexdigest()

def check(entry):
    short=entry['candidate_short'];long=entry['candidate_long']
    text=short+'\n'+long
    try:
        return check_tools(entry, text)
    except (subprocess.TimeoutExpired, RuntimeError, ValueError) as exc:
        return {'package':entry['package'], 'description_id':entry.get('description_id'),
            'source_sha256':entry.get('source_sha256'), 'candidate_sha256':sha(text),
            'tool_error':type(exc).__name__, 'svlang':{}, 'hunspell_unknown':[],
            'advisory_only':True, 'autoapproved':False}

def check_tools(entry, text):
    from ddtp_svlang_batch import report
    sv_report=report(text)
    hu=subprocess.run(['hunspell','-p','/dev/null','-d',str(DICT),'-l'],input=text,text=True,capture_output=True,timeout=30)
    if hu.returncode!=0:raise RuntimeError('hunspell: '+hu.stderr[:300])
    unknown=sorted(set(word.strip() for word in hu.stdout.splitlines() if word.strip()))
    return {'package':entry['package'],'description_id':entry.get('description_id'),
        'source_sha256':entry.get('source_sha256'),'candidate_sha256':sha(text),
        'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'svlang':{'naturalness_score':sv_report.get('naturalness_score'),
                  'rare_words':sv_report.get('rare_words',[]),
                  'naturalness_issues':sv_report.get('naturalness_issues',[]),
                  'anglicisms':sv_report.get('anglicisms',[]),
                  'writing_issues':sv_report.get('writing_issues',[]),
                  'statistics':sv_report.get('statistics',{})},
        'hunspell_unknown':unknown,
        'advisory_only':True,'autoapproved':False}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('batches',nargs='+',type=Path)
    args=parser.parse_args()
    if not DICT.with_suffix('.dic').exists() or not DICT.with_suffix('.aff').exists():
        parser.error('hunspell-sv dictionary not found')
    for batch in args.batches:
        entries=json.loads(batch.read_text(encoding='utf-8'))
        report=batch.with_name(batch.stem+'.sprakcheck.jsonl')
        counts={'entries':0,'svlang_anglicisms':0,'svlang_writing_issues':0,'hunspell_unknown':0}
        with report.open('w',encoding='utf-8') as output:
            for entry in entries:
                if not (entry.get('language_checked') or entry.get('advisory_only')) or not entry.get('candidate_long'):
                    continue
                result=check(entry)
                output.write(json.dumps(result,ensure_ascii=False)+'\n')
                counts['entries']+=1
                counts['svlang_anglicisms']+=len(result['svlang'].get('anglicisms',[]))
                counts['svlang_writing_issues']+=len(result['svlang'].get('writing_issues',[]))
                counts['hunspell_unknown']+=len(result['hunspell_unknown'])
        print(report.name,counts)

if __name__=='__main__':main()
