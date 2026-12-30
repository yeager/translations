#!/usr/bin/env python3
"""Stage DVB scan tables after item-by-item list comparison."""
import fcntl, hashlib, json, re, textwrap, time
from pathlib import Path
from ddtp_workbench_semantic_stage import ROOT, stage, append, triage, structure_issues
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_surface_language import issues

COUNTRIES = {
'Austria':'Österrike','Belgium':'Belgien','Brazil':'Brasilien','Switzerland':'Schweiz',
'Czech Republic':'Tjeckien','Germany':'Tyskland','Denmark':'Danmark','Spain':'Spanien',
'Finland':'Finland','France':'Frankrike','Hungary':'Ungern','Iceland':'Island',
'Luxembourg':'Luxemburg','Netherlands':'Nederländerna','Norway':'Norge','Sweden':'Sverige',
'Andorra':'Andorra','Argentina':'Argentina','Australia':'Australien','Åland Islands':'Åland',
'Greece':'Grekland','Hong Kong':'Hongkong','Croatia':'Kroatien','Ireland':'Irland',
'Israel':'Israel','Iran, Islamic Republic of':'Iran','Italy':'Italien','Lithuania':'Litauen',
'Latvia':'Lettland','New Zealand':'Nya Zeeland','Poland':'Polen','Portugal':'Portugal',
'Romania':'Rumänien','Slovenia':'Slovenien','Slovakia':'Slovakien',
'United Kingdom':'Storbritannien','Taiwan, Province of China':'Taiwan','Vietnam':'Vietnam',
'United States':'USA',
}
def main():
 raw=next(x for x in json.loads((ROOT/'DDTP-source-review-316.json').read_text()) if x['package']=='dtv-scan-tables')
 source=re.split(r'\n[ \t]*\.[ \t]*\n',raw['original_long'].strip())
 assert len(source)==6
 lists=[]
 for index, translate in [(2,True),(3,False),(4,True),(5,True)]:
  lines=source[index].splitlines()
  names=[x.strip() for x in lines[1:] if x.strip()]
  assert names and len(set(names))==len(names)
  lists.append([COUNTRIES[n] if translate else n for n in names])
 assert [len(x) for x in lists]==[16,43,38,1]
 headings=['Innehåller DVB-C-tabeller för följande länder:',
           'Innehåller DVB-S-tabeller för följande leverantörer:',
           'Innehåller DVB-T-tabeller för följande länder:',
           'Innehåller ATSC-tabeller för följande länder:']
 wrap=lambda p:textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
 paragraphs=[wrap('Inledande inställningstabeller för DVB-enheter som stöder standarderna DVB-C, DVB-T, DVB-S och ATSC.'),
 wrap('Dessa söktabeller tillhandahölls tidigare som en del av paketet dvb-apps, men uppströmsprojektet har sedan dess beslutat att dela ut söktabellerna till ett eget separat dtv-scan-tables-förråd för att förenkla underhållet av båda paketen.')]
 paragraphs += [wrap(h)+'\n'+'\n'.join('  '+n for n in names) for h,names in zip(headings,lists)]
 long='\n .\n'.join(paragraphs)
 row={k:raw[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
 row.update(candidate_short='Inledande sökfiler för digital videoutsändning (DVB)',candidate_long=long,
            language_checked=True,live_source_checked=True,second_pass_checked=False)
 validate(row)
 assert not structure_issues(raw['original_long'],long) and not triage(row)['issues']
 assert not issues(row)
 entry=dict(package=row['package'],source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
            item=row,status='compared',protocol='local-assistant-source-v1',
            manual_note='Compared each country and provider list in source order; preserved satellite names and standards.',
            compared_at=time.time(),timestamp=time.time())
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing=json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())
  assert not any(x['package']==row['package'] for x in existing)
  stage([(row,entry)])
  append(entry)
if __name__=='__main__':main()
