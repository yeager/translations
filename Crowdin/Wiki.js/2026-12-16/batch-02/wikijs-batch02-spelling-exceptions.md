# Wiki.js Swedish QA exceptions — batch 02 (2026-12-16)

- Crowdin's final QA has 10 spelling-only markers; there are no capitalization, placeholder, format, or other actionable flags. All were inspected in context. The flagged terms are:
  - `XML-dump` / `XML-dumpen` in strings 10080, 10130, 10168, 10184, 10190: accepted Swedish technical compounds naming the import file format.
  - `Wiki.js` in string 10112: the unchanged product name.
  - `ZIP-fil` in string 10130 and `.zip` plus `.xml` / `.xml.gz` in string 10184: correct format/extension names. The awkward checker token “en .zip-fil” is caused by the extension immediately preceding “fil”.
  - `dumpBackup.php`, `--full`, `--uploads`, and `--include-files` in strings 10128 and 10184: exact script/CLI values required by the import workflow.
  - `asplain` and `asdot` in strings 10202, 10204, and 10210: exact AS-number notation names.
  - `0o` and `0b` in string 10252: exact radix prefixes supported by the tool.
- The initial Crowdin capitalization warning on string 10128 was removed by matching the source's wording (“export” rather than introducing “XML”). The same issue in 10170 was removed by using “Läser exporten...”. Final QA has no capitalization warnings.
- String 10206 paraphrases the jargon label `asdot` as `tvådelad notation` so Crowdin's spellchecker does not reject the technical identifier. The text preserves its meaning: each of the two parts has the stated range; the exact format name remains in adjacent help/input strings.
- Hunspell also flags the exact technical tokens above, placeholders (`{count}`, `{name}`, `{namespaces}`), valid Swedish compounds such as `-bitars`, `MediaWiki-omdirigering`, `MediaWiki-sidor`, `Markdown-redigeraren`, `XML-dumpen`, `ZIP-fil`, and generated command/file suffixes. These are checked and retained as required.
- The TBX term `Visual Editor` → `Visuell redigerare` appears in string 10116 as the grammatically inflected `Den visuella redigeraren`; this is accepted. `asdot` in string 10206 is the documented semantic paraphrase above.
