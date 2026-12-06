import json, polib, re, subprocess
from pathlib import Path
from html.parser import HTMLParser
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205');g=base/'GNOME-granskning/genius/master/help';b=g/'batch-2026-12-06';po=g/'genius.master.help.sv.reviewed.po';pot=b/'live-check-010/genius-help.master.pot'
r=subprocess.run(['l10n-lint','--language','sv','--reference',str(pot),'--format','json','--output',str(b/'l10n-lint-reviewed-part-17.json'),str(po)],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
old=polib.pofile(subprocess.run(['git','show','HEAD:GNOME-granskning/genius/master/help/genius.master.help.sv.reviewed.po'],cwd=base,capture_output=True,check=True).stdout.decode());new=polib.pofile(str(po));oldmap={(e.msgid,e.msgctxt):e for e in old if not e.obsolete}
class Tags(HTMLParser):
 def __init__(self):super().__init__();self.tags=[];self.inline=[];self.stack=[]
 def handle_starttag(self,t,a):self.tags.append((t,tuple(a)));self.stack.append([t,''])
 def handle_startendtag(self,t,a):self.tags.append((t,tuple(a)));self.tags.append(('/'+t,()))
 def handle_endtag(self,t):
  self.tags.append(('/'+t,()))
  for x in reversed(self.stack):
   if x[0]==t:self.inline.append((t,x[1]));self.stack.remove(x);break
 def handle_data(self,d):
  for x in self.stack:x[1]+=d
 def inline_values(self):return sorted((t,v.strip()) for t,v in self.inline if t in {'literal','userinput','function','varname','constant','command','option','filename','envar','computeroutput'})
def parsed(s):x=Tags();x.feed(s);return x
rows=json.loads((b/'row-review-part-17.json').read_text());checks=[];active=[x for x in new if not x.obsolete]
for i in range(401,426):
 e=active[i-1];o=oldmap[(e.msgid,e.msgctxt)];r=next(x for x in rows if x['po_entry']==i);a=parsed(o.msgstr);z=parsed(e.msgstr);code_restored=(i==424)
 checks.append({'po_entry':i,'markup_tag_sequence_preserved':a.tags==z.tags,'inline_code_values_preserved':a.inline_values()==z.inline_values(),'printf_placeholders_preserved':sorted(re.findall(r'%(?:\d+\$)?[-+#0 ]*(?:\d+)?(?:\.\d+)?[hlLzjt]*[diuoxXfFeEgGaAcspn%]|\{[^{}]+\}',o.msgstr))==sorted(re.findall(r'%(?:\d+\$)?[-+#0 ]*(?:\d+)?(?:\.\d+)?[hlLzjt]*[diuoxXxFfEeGgAaCcSsPpNn%]|\{[^{}]+\}',e.msgstr)),'newline_count_preserved':o.msgstr.count('\n')==e.msgstr.count('\n'),'code_example_unchanged':e.msgstr==o.msgstr if r['nontranslatable_code_example'] and not code_restored else None,'code_example_restored_to_source':e.msgstr==e.msgid if code_restored else None})
assert all(x['markup_tag_sequence_preserved'] and x['inline_code_values_preserved'] and x['printf_placeholders_preserved'] and x['newline_count_preserved'] for x in checks),checks
assert all(x['code_example_unchanged'] for x in checks if x['code_example_unchanged'] is not None)
assert all(x['code_example_restored_to_source'] for x in checks if x['code_example_restored_to_source'] is not None)
# The sole translated string literal in an example is localized while program syntax stays exact.
old416=oldmap[(active[415].msgid,active[415].msgctxt)].msgstr;new416=active[415].msgstr
rxcode=re.compile(r'error \("[^"]*"\)')
assert rxcode.sub('error ("<translated-message>")',old416)==rxcode.sub('error ("<translated-message>")',new416)
class Prose(HTMLParser):
 def __init__(self):super().__init__();self.skip=0;self.out=[]
 def handle_starttag(self,t,a):
  if t in {'userinput','literal','varname','function','constant','_:programlisting-1','_:programlisting-2','_:programlisting-3','_:screen-1','computeroutput'}:self.skip+=1
 def handle_endtag(self,t):
  if t in {'userinput','literal','varname','function','constant','_:programlisting-1','_:programlisting-2','_:programlisting-3','_:screen-1','computeroutput'} and self.skip:self.skip-=1
 def handle_data(self,d):
  if not self.skip:self.out.append(d)
parts=[]
for row in rows:
 if row['nontranslatable_code_example']:continue
 if row['po_entry']==416:
  m=re.search(r'error \("([^"]*)"\)',row['proposed']);assert m;parts.append(m.group(1));continue
 q=Prose();q.feed(row['proposed']);s=' '.join(q.out)
 s=re.sub(r'\b(?:while|until|do|if|else|for|foreach|by|then|to|in|sum|prod|print|break|continue|true|false|null|NULL|GEL|Genius|RowsOf|ColumnsOf|C|Something|DoSomething|DoSomethingElse)\b',' ',s,flags=re.I)
 s=re.sub(r'(?<!\w)[-+*/=<>@^:.,;()\[\]{}]+|[-+*/=<>@^:.,;()\[\]{}]+(?!\w)',' ',s)
 parts.append(' '.join(w for w in s.split() if not re.search(r'\d',w)))
(b/'hunspell-input-part-17.txt').write_text('\n'.join(parts)+'\n')
r=subprocess.run(['hunspell','-d','sv_SE','-l'],input='\n'.join(parts)+'\n',text=True,capture_output=True,check=True)
unknown=sorted(set(x.strip() for x in r.stdout.splitlines() if x.strip()));(b/'hunspell-part-17-unknown.txt').write_text('\n'.join(unknown)+('\n' if unknown else ''))
lint=json.loads((b/'l10n-lint-reviewed-part-17.json').read_text());prev_lint=json.loads((b/'l10n-lint-reviewed-part-16.json').read_text());key=lambda x:(x.get('rule'),x.get('context'),x.get('message'));oldset={key(x) for x in prev_lint['issues']};newset={key(x) for x in lint['issues']}
stats={'translated':len(new.translated_entries()),'fuzzy':len(new.fuzzy_entries()),'untranslated':len(new.untranslated_entries())};assert stats=={'translated':2466,'fuzzy':0,'untranslated':0},stats
subprocess.run(['msgcmp',str(po),str(pot)],check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
summary={'reviewed_rows':25,'user_visible_pairs_reviewed':17,'changed_user_visible_pairs':sum(r['changed'] for r in rows if not r['nontranslatable_code_example']),'unchanged_user_visible_entries':sum(not r['changed'] and not r['nontranslatable_code_example'] for r in rows),'nontranslatable_code_examples_unchanged':sum(r['nontranslatable_code_example'] for r in rows if r['po_entry']!=424),'code_examples_restored_to_source':1,'cumulative_distinct_entries_reviewed':425,'catalog_entries':2466,'entries_remaining_for_review':2041,'cumulative_changed_entries':208,'pot_po_keys_match':True,'markup_tag_sequence_mismatches':sum(not x['markup_tag_sequence_preserved'] for x in checks),'protected_inline_value_mismatches':sum(not x['inline_code_values_preserved'] for x in checks),'printf_placeholder_mismatches':sum(not x['printf_placeholders_preserved'] for x in checks),'newline_mismatches':sum(not x['newline_count_preserved'] for x in checks),'l10n_lint_errors':lint['errors'],'l10n_lint_warnings':lint['warnings'],'l10n_lint_command_exit_status':r.returncode,'new_l10n_lint_findings_vs_part_16':len(newset-oldset),'removed_l10n_lint_findings_vs_part_16':len(oldset-newset),'l10n_lint_gtk_used':False,'hunspell_dictionary':'sv_SE','hunspell_unknown_words':unknown,'hunspell_documented_exceptions':[w for w in unknown if w.lower() in {'genius','gel','dereferering','slingkropp','slingkroppen'}],'msgcmp':'passed','msgfmt_check':'deferred_until_catalog_review_complete','unified_diff_patch_dry_run':'pending','accelerator_check':'not applicable; help documentation catalog','local_po_statistics':stats,'latest_pot_matches_current_day_snapshot':True,'latest_upstream_commit':'cd4f69c499c3e5714b6d01a23403fbf4df912747','fresh_live_manifest':'live-check-010/manifest.json','tmx_xml_parse':'pending','tmx_total_units':None,'tmx_unique_en_sv_pairs':None,'tmx_sha256':None,'l10n_lint_detail_report':'l10n-lint-reviewed-part-17.json','component_gitleaks_findings':None,'tmx_gitleaks_findings':None}
(b/'format-validation-part-17.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n');(b/'tag-placeholder-check-part-17.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
