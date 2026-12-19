const fs = require('fs');
const path = require('path');
const ts = require('typescript');
const d = __dirname;
const rows = JSON.parse(fs.readFileSync(path.join(d, 'reviewed-changes.json'), 'utf8'));
const srcPath = path.join(d, 'source-v18.0.2-en.ts');
const targetPath = path.join(d, 'target-sv.ts');
const srcText = fs.readFileSync(srcPath, 'utf8');
const targetText = fs.readFileSync(targetPath, 'utf8');
const srcFile = ts.createSourceFile(srcPath, srcText, ts.ScriptTarget.Latest, true, ts.ScriptKind.TS);
const targetFile = ts.createSourceFile(targetPath, targetText, ts.ScriptTarget.Latest, true, ts.ScriptKind.TS);
function diagnostics(file) {
  return file.parseDiagnostics.map(d => ({ message: ts.flattenDiagnosticMessageText(d.messageText, '\n'), start: d.start }));
}
function root(file) {
  const decl = file.statements.find(ts.isVariableStatement)?.declarationList.declarations[0];
  if (!decl || !decl.initializer || !ts.isObjectLiteralExpression(decl.initializer)) throw new Error('Expected exported locale object');
  return decl.initializer;
}
function lookup(node, parts) {
  for (const part of parts) {
    if (!ts.isObjectLiteralExpression(node)) throw new Error(`Not an object at ${part}`);
    const prop = node.properties.find(p => ts.isPropertyAssignment(p) && (ts.isStringLiteral(p.name) || ts.isIdentifier(p.name)) && p.name.text === part);
    if (!prop) throw new Error(`Missing context key ${part}`);
    node = prop.initializer;
  }
  return node;
}
function flatten(node, prefix, out) {
  if (!ts.isObjectLiteralExpression(node)) throw new Error(`Expected locale object at ${prefix.join('.')}`);
  for (const prop of node.properties) {
    if (!ts.isPropertyAssignment(prop) || !(ts.isStringLiteral(prop.name) || ts.isIdentifier(prop.name))) continue;
    const key = prop.name.text;
    const parts = [...prefix, key];
    if (ts.isStringLiteral(prop.initializer)) out.push({ context: parts.join('.'), text: prop.initializer.text });
    else if (ts.isObjectLiteralExpression(prop.initializer)) flatten(prop.initializer, parts, out);
    else throw new Error(`Unexpected value type at ${parts.join('.')}`);
  }
}
if (diagnostics(srcFile).length || diagnostics(targetFile).length) throw new Error(JSON.stringify({ source: diagnostics(srcFile), target: diagnostics(targetFile) }));
const spans = [];
for (const row of rows) {
  const parts = row.context.split('.').slice(1);
  const sourceNode = lookup(root(srcFile), parts);
  const targetNode = lookup(root(targetFile), parts);
  if (!ts.isStringLiteral(sourceNode) || sourceNode.text !== row.source) throw new Error(`Official source mismatch ${row.stringId}: ${sourceNode.getText(srcFile)} !== ${row.source}`);
  if (!ts.isStringLiteral(targetNode) || targetNode.text !== row.source) throw new Error(`Target fallback mismatch ${row.stringId}: ${targetNode.getText(targetFile)} !== ${row.source}`);
  spans.push({ start: targetNode.getStart(targetFile), end: targetNode.end, value: JSON.stringify(row.translation), stringId: row.stringId, context: row.context });
}
let output = targetText;
for (const span of spans.sort((a, b) => b.start - a.start)) output = output.slice(0, span.start) + span.value + output.slice(span.end);
const reviewedPath = path.join(d, 'reviewed-full-sv.ts');
fs.writeFileSync(reviewedPath, output);
const reviewedFile = ts.createSourceFile(reviewedPath, output, ts.ScriptTarget.Latest, true, ts.ScriptKind.TS);
if (diagnostics(reviewedFile).length) throw new Error(JSON.stringify(diagnostics(reviewedFile)));
fs.writeFileSync(path.join(d, 'ts-parse-check.json'), JSON.stringify({ officialSource: diagnostics(srcFile), originalSwedish: diagnostics(targetFile), reviewedSwedish: diagnostics(reviewedFile), changedStrings: spans.length, changedContexts: spans.map(x => x.context), parse: 'pass' }, null, 2) + '\n');
const sourceTranslation = lookup(root(srcFile), ['translation']);
const targetTranslation = lookup(root(reviewedFile), ['translation']);
const sourceRows = []; const targetRows = [];
flatten(sourceTranslation, [], sourceRows); flatten(targetTranslation, [], targetRows);
if (sourceRows.length !== targetRows.length) throw new Error('Full source and target locale key counts differ');
const sourceMap = new Map(sourceRows.map(x => [x.context, x.text]));
const targetMap = new Map(targetRows.map(x => [x.context, x.text]));
if (sourceMap.size !== targetMap.size || [...sourceMap.keys()].some(k => !targetMap.has(k))) throw new Error('Full source and target locale key sets differ');
const fullRows = [...sourceMap].filter(([context]) => !context.startsWith('slashMenu.aliases.')).map(([context, source]) => ({ context, source, translation: targetMap.get(context), untranslatedFallback: source === targetMap.get(context) }));
fs.writeFileSync(path.join(d, 'full-file-strings.json'), JSON.stringify({ totalStrings: sourceRows.length, codeAliasesExcluded: sourceRows.length - fullRows.length, userFacingStrings: fullRows.length, unchangedEnglishFallbacks: fullRows.filter(x => x.untranslatedFallback).length, entries: fullRows }, null, 2) + '\n');
console.log(JSON.stringify({ changedStrings: spans.length, fullFileStrings: fullRows.length, parse: 'pass' }));
