#!/usr/bin/env python3
"""Build the Discourse-specific Swedish Crowdin PO/TMX memory from API snapshots.

Input files are raw branch and source snapshots from the Discourse localization
workspace. Translations not marked as machine pretranslations are exported with Crowdin QA
status as provenance; every match remains a suggestion.
"""
from __future__ import annotations
import argparse, json, re
from datetime import datetime, timezone
from pathlib import Path
import xml.etree.ElementTree as ET
import polib

XML_LANG='{http://www.w3.org/XML/1998/namespace}lang'
FORBIDDEN={c for c in range(32) if c not in (9,10,13)}
PLACEHOLDER=re.compile(r'%(?:\{[^}]+\}|[1-9]\$[a-zA-Z])|\$\{[^}]+\}|\{\{[^}]+\}\}')

def xml_segment(parent, value):
    """Write plain text safely; encode XML 1.0-forbidden controls reversibly."""
    seg=ET.SubElement(parent,'seg');cursor=0;part=0;last=None
    for i,ch in enumerate(value):
        if ord(ch) not in FORBIDDEN: continue
        text=value[cursor:i]
        if last is None:seg.text=(seg.text or '')+text
        else:last.tail=(last.tail or '')+text
        part+=1;last=ET.SubElement(seg,'ph',{'x':str(part),'type':'x-control'})
        last.text=f'U+{ord(ch):04X}';cursor=i+1
    tail=value[cursor:]
    if last is None:seg.text=tail
    else:last.tail=(last.tail or '')+tail

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--snapshot-dir',type=Path,required=True,help='directory with project-P-branch-B.json and project-P-branch-B-strings.json')
    ap.add_argument('--output-dir',type=Path,required=True)
    ap.add_argument('--generated-at',default=datetime.now(timezone.utc).isoformat(timespec='seconds'))
    args=ap.parse_args();out=args.output_dir;out.mkdir(parents=True,exist_ok=True)
    source_map={}; branch_meta={}; source_count=0
    for path in sorted(args.snapshot_dir.glob('project-*-branch-*-strings.json')):
        data=json.loads(path.read_text(encoding='utf-8'));pid=data['projectId'];bid=data['branchId']
        branch_meta[(pid,bid)]={'component':data['component'],'branch':data['branch'],'sourceRetrievedAt':data['retrievedAt']}
        for s in data['strings']:
            source_map[(pid,bid,s['id'])]=s;source_count+=1
    po=polib.POFile();po.metadata={'Project-Id-Version':'Discourse Crowdin Swedish TM','PO-Revision-Date':args.generated_at,'Last-Translator':'Discourse Crowdin contributors','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
    root=ET.Element('tmx',{'version':'1.4'});header=ET.SubElement(root,'header',{'creationtool':'swedish-tm','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'en','srclang':'en','o-tmf':'Crowdin API','creationdate':datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')});ET.SubElement(header,'note').text='Swedish Discourse translations from Crowdin. Entries marked as machine pretranslations are excluded; QA status is recorded per unit. All entries are suggestions and require contextual review.';body=ET.SubElement(root,'body')
    stats={'retrievedBranches':0,'branchTranslationRecords':0,'exportedPairs':0,'excludedPretranslated':0,'includedQaFailed':0,'includedQaUnknown':0,'includedQaPassed':0,'excludedHiddenOrDuplicate':0,'excludedEmpty':0,'excludedFormatMismatch':0,'formatMismatchExamples':[],'missingSource':0,'byBranch':{},'qaFailedByBranch':{}}
    seen=set();missing=[]
    for path in sorted(args.snapshot_dir.glob('project-*-branch-*.json')):
        if path.name.endswith('-strings.json'): continue
        data=json.loads(path.read_text(encoding='utf-8'));pid=data['projectId'];bid=data['branchId'];component=data['component'];branch=data['branch'];stats['retrievedBranches']+=1
        report={'retrievedAt':data.get('retrievedAt'),'records':len(data['translations']),'exported':0,'pretranslated':0,'qaFailed':0,'qaUnknown':0,'qaPassed':0,'hiddenOrDuplicate':0,'missingSource':0}
        for t in data['translations']:
            stats['branchTranslationRecords']+=1
            if t.get('isPreTranslated'):
                stats['excludedPretranslated']+=1;report['pretranslated']+=1;continue
            qa=t.get('qaIssuesStatus') or 'unknown'
            s=source_map.get((pid,bid,t.get('stringId')))
            if not s:
                stats['missingSource']+=1;report['missingSource']+=1;missing.append({'projectId':pid,'branchId':bid,'stringId':t.get('stringId'),'translationId':t.get('translationId')});continue
            if s.get('isHidden') or s.get('isDuplicate') or s.get('masterStringId'):
                stats['excludedHiddenOrDuplicate']+=1;report['hiddenOrDuplicate']+=1;continue
            if not t.get('text') or not s.get('text'):
                stats['excludedEmpty']+=1;continue
            category=t.get('pluralCategoryName') or 'none';src=s['text']
            if isinstance(src,dict):
                if category not in src:
                    stats['missingSource']+=1;report['missingSource']+=1;missing.append({'projectId':pid,'branchId':bid,'stringId':s['id'],'translationId':t.get('translationId'),'category':category});continue
                src=src[category]
            elif category not in ('none',''):
                # Crowdin occasionally returns plural metadata for a source
                # exported as one text segment; keep the segment as it appears.
                pass
            tgt=t['text'];translation_id=t.get('translationId')
            source_placeholders=sorted(PLACEHOLDER.findall(src));target_placeholders=sorted(PLACEHOLDER.findall(tgt))
            if src.endswith('\n')!=tgt.endswith('\n') or source_placeholders!=target_placeholders:
                stats['excludedFormatMismatch']+=1
                if len(stats['formatMismatchExamples'])<100:stats['formatMismatchExamples'].append({'projectId':pid,'branchId':bid,'stringId':s['id'],'translationId':translation_id,'placeholderMismatch':source_placeholders!=target_placeholders,'trailingNewlineMismatch':src.endswith('\n')!=tgt.endswith('\n')})
                continue
            key=(pid,bid,s['id'],category,tgt)
            if key in seen:continue
            seen.add(key)
            if qa=='failed':stats['includedQaFailed']+=1;report['qaFailed']+=1
            elif qa=='passed':stats['includedQaPassed']+=1;report['qaPassed']+=1
            else:stats['includedQaUnknown']+=1;report['qaUnknown']+=1
            context=f'discourse/{pid}/{bid}/{s["id"]}/{category}/{translation_id or "unknown"}'
            entry=polib.POEntry(msgctxt=context,msgid=src,msgstr=tgt)
            entry.comment='\n'.join([f'from yeager:discourse:{component}:{branch}',f'Crowdin project {pid}; branch {bid}; string {s["id"]}; translation {translation_id}; form {category}; QA {qa}.','Crowdin suggestions require contextual review before reuse.'])
            if s.get('identifier'):entry.tcomment='Identifier: '+str(s['identifier'])
            po.append(entry)
            tu=ET.SubElement(body,'tu')
            for typ,val in [('project','yeager:discourse'),('component',str(component)),('branch',str(branch)),('projectId',str(pid)),('branchId',str(bid)),('stringId',str(s['id'])),('translationId',str(translation_id or '')),('pluralCategoryName',str(category)),('qaIssuesStatus',str(qa))]:
                ET.SubElement(tu,'prop',{'type':typ}).text=val
            if s.get('context'):ET.SubElement(tu,'note').text=''.join(ch if ord(ch)>=32 or ch in '\t\n\r' else f'[U+{ord(ch):04X}]' for ch in str(s['context']))
            en=ET.SubElement(tu,'tuv',{XML_LANG:'en'});xml_segment(en,src)
            sv=ET.SubElement(tu,'tuv',{XML_LANG:'sv'});xml_segment(sv,tgt)
            stats['exportedPairs']+=1;report['exported']+=1
        stats['byBranch'][f'{pid}:{bid}:{component}/{branch}']=report
        stats['qaFailedByBranch'][f'{pid}:{bid}']=report['qaFailed']
    po_path=out/'sv-discourse.po';tmx_path=out/'sv-discourse.tmx';po.save(str(po_path))
    ET.indent(root,space='  ');ET.ElementTree(root).write(tmx_path,encoding='UTF-8',xml_declaration=True)
    manifest={'generatedAt':args.generated_at,'sourceLanguage':'en','targetLanguage':'sv','crowdinProjectCount':93,'inventoriedBranchCount':94,'sourceRecordsLoaded':source_count,'sourceSnapshots':{f'{pid}:{bid}':meta for (pid,bid),meta in branch_meta.items()},'filters':{'pretranslated':'excluded','qaIssuesStatus':'all retained as provenance; failed/inProgress/unknown entries need manual review','hiddenOrDuplicate':'excluded','empty':'excluded','formatMismatch':'trailing newline or placeholder mismatch excluded'},**stats,'missingSourceExamples':missing[:100],'artifacts':{'po':po_path.name,'tmx':tmx_path.name}}
    (out/'discourse-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:manifest[k] for k in ('retrievedBranches','branchTranslationRecords','sourceRecordsLoaded','exportedPairs','excludedPretranslated','includedQaPassed','includedQaFailed','includedQaUnknown','excludedHiddenOrDuplicate','excludedEmpty','excludedFormatMismatch','missingSource')},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
