// Translations. Every phrase MASS shows is written in English in the code, passed through t(); a language file
// (lang/<code>.json, such as lang/de.json) maps each English phrase to its translation:
//
//   { "_language": "Deutsch", "Opening the shelf": "Regal wird geöffnet", "{name} is back": "{name} ist zurück" }
//
// A phrase missing from the file (or left empty) shows in English, so a part-done translation still works.
// {name}-style placeholders are filled in after translating, so a translation can put them anywhere.
// mark() only marks a phrase for translation (tools/lang.py finds it) for tables that are translated later with t().
// See docs/guide/translating.md.

let dict = {}, code = 'en';

export const mark = s => s;

export function t(s, vars) {
  let out = (dict[s] || s);
  if (vars) out = out.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? String(vars[k]) : m));
  return out;
}

// one of two phrases by a number: t(n === 1 ? 'one' : 'many'), as a function so the code reads plainly.
// (Languages with more plural forms than English use the "many" phrase for all of them for now.)
export const tn = (n, one, many, vars) => t(n === 1 ? one : many, { n, ...vars });

export const language = () => code;
// the language for dates and numbers (toLocaleDateString and the like)
export const locale = () => (code === 'en' ? 'en-GB' : code);

export async function loadLanguage(c) {
  code = 'en'; dict = {};
  if (!c || c === 'en' || !/^[a-z]{2,3}(-[A-Za-z]{2,4})?$/.test(c)) return;
  try {
    const r = await fetch(`lang/${c}.json`, { cache: 'no-store' });
    if (!r.ok) return;
    const j = await r.json();
    for (const [k, v] of Object.entries(j)) if (!k.startsWith('_') && typeof v === 'string' && v.trim()) dict[k] = v;
    code = c;
    document.documentElement.lang = c;
  } catch (e) { dict = {}; }
}
