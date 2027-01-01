# Nelson – Swedish drafts for upstream source files

The hosted Weblate component uses locale/nelson-en_US.json, which was absent from the checked upstream master revision. The upstream locale directory instead contains separate error and UI files. The source snapshots match the commit in upstream-revision.txt.

The two sv_SE JSON files preserve all 7,664 upstream keys. The draft reuses matching local translations and uses the local Argos model for additional English messages. Reviewed overrides correct identified errors, including unchanged English text and duplicated words. methods.json records the provenance of each unique English message.

These are working drafts. Most unique messages still require semantic review. No upstream or Weblate submission was made. The hosted component's keys cannot be replaced with these differently structured files.

The build checks key coverage and protected formatting tokens. Gettext, l10n-lint, svlang, Hunspell Swedish, Swedish terminology and translation-memory tools were run. The lint report records the remaining warnings. Term and memory matches are suggestions and do not certify meaning.

## Diagnostic review

An additional 102 diagnostic messages were rewritten after screening for English error prefixes left in Swedish. diagnostic-review.json records the original and revised text. The revisions preserve code identifiers, format markers and literal option values. In particular, default and other option names remain in English where they are program inputs.

The rebuilt 7,664-key catalog passes the protected-token checks. L10n-lint reports 0 errors and 108 warnings. Some warnings remain for punctuation, repeated words and formatting conventions. The remaining machine translations still need semantic review.

## Literal values and numerical diagnostics

The follow-up preserves literal option values in 54 messages, including values such as 'on', 'off', 'auto' and 'default'. The review corrected two cases where the parameter name and values appeared in a different order in Swedish. Three solver termination messages and eight technical messages were also revised. Paths and command arguments remain usable as written.

The updated catalog passed protected-token checks. L10n-lint reports 0 errors and 111 warnings. These corrections do not establish full semantic review of the remaining machine-generated messages.

The option follow-up corrected 12 further messages, retaining exact option names and values. See option-followup.json. The complete draft was rebuilt and checked again.

The negation follow-up corrected 16 further diagnostics, including missing dependencies and failed operations. The updated draft passes the protected-token checks and has 0 lint errors and 112 warnings.

The character-type follow-up revised 120 messages to use Swedish text-processing terms such as teckenvektor and teckenarray. Ten ambiguous cases were rewritten separately. character-review.json records the changes. The full catalog still requires semantic review. L10n-lint reports 0 errors and 115 warnings.

The data terminology follow-up revised 83 messages concerning input/output arguments, arrays and tables. Thirty-two table-related messages were rewritten to correct false friends and grammar. See data-terms-review.json and table-translations.txt. The catalog retains its 7,664 keys and passes token checks; lint reports 0 errors and 115 warnings.

The type-name follow-up corrected 47 messages in which the code types double and single had been translated. Six double-click or non-type uses were left unchanged. See type-review.json and type-translations.txt. The catalog passes protected-token checks and lint reports 0 errors and 116 warnings.

The mathematical-real follow-up reviewed 79 messages. The revisions use reell for mathematical values and correct additional mistranslations of variable names, points and numeric types. See real-review.json and real-translations.txt. The catalog passes protected-token checks; lint reports 0 errors and 116 warnings.

The lint follow-up corrected 17 messages, including numeric ranges, decimal precision, UI labels and technical terminology. See lint-followup.json. The rebuilt catalog passes format checks and has 0 lint errors and 104 warnings. Semantic review remains incomplete.

The scalar follow-up corrected 45 occurrences of the mistranslated mathematical term scalar and three application-related labels. See scalar-review.json and scalar-followup.json. Semantic review remains incomplete.

The call and application follow-up corrected 15 technical messages, including literal command options. See call-review.json. Semantic review remains incomplete.

The property review revised 59 messages using egenskap for software properties and skrivskyddad for read-only. Literal option values are preserved. See property-review.json. Semantic review remains incomplete.

The file access review revised 20 messages, including read-only status, browser rendering and literal option names. See file-access-review.json. Semantic review remains incomplete.

The cell-array review revised 14 messages, preserving option names and using cellmatris consistently. See cell-array-review.json. Semantic review remains incomplete.

The timetable and variable-name review revised 15 messages, correcting nonempty and preserving technical identifiers. See timetable-review.json. Semantic review remains incomplete.

The graphics review revised 29 messages distinguishing axes objects from coordinate axes and correcting plottable and handle terminology. See graphics-review.json. Semantic review remains incomplete.

The operator review revised 21 messages concerning mathematical rank, operators and bytecode diagnostics. See operator-review.json. Semantic review remains incomplete.

The indexing review revised 21 messages, replacing mistranslations of subscript with index and preserving code examples. See index-review.json. Semantic review remains incomplete.

The return-value review revised 11 messages, correcting function calls, recursion and returned values. See return-review.json. Semantic review remains incomplete.

The parser review revised 21 messages, including XML and XSD diagnostics, smart indentation and loader tokens. See parser-review.json. Semantic review remains incomplete.

The sparse-array review revised 29 messages, correcting technical terminology and data type names. See sparse-review.json. Semantic review remains incomplete.

The literal-alignment pass corrected quoted option and identifier values in 96 messages. Most replacements were generated by comparing quoted source and target spans, with selected manual rewrites. See review-literals.py and literal-review.json. These changes do not constitute full semantic review.

The numeric-literal pass corrected four interval and exponent expressions. The new check-numeric-literals.py verifies 80 source expressions against the target. See numeric-literal-review.json. Semantic review remains incomplete.

The precision-type review corrected 9 messages where single and double denote code types. See precision-type-review.json. Semantic review remains incomplete.

The logical-type review revised 11 messages, including Dither and logical array types. See logical-review.json. Semantic review remains incomplete.

The format-artifact review corrected seven messages containing stray model markers or broken English. check-format-order.py checks 1,288 unnumbered format sequences and screens for stray markers. This cannot verify the meaning of repeated same-type arguments. See format-artifact-review.json.

The identifier review corrected 32 messages containing code names, including registry environment variables, object methods and type names. See identifier-review.json. Semantic review remains incomplete.

## Matrix and numerical terminology follow-up

The matrix-followup.json review records 66 corrections to mathematical diagnostics, including eigenvalues, Hermitian matrices and input validation. The rebuilt drafts retain all source keys. Format sequence and numeric literal checks passed. The full catalog still has l10n-lint warnings and 4,105 unique machine drafts requiring semantic review. These files have not been submitted to Weblate.

## Solver terminology follow-up

The solver-followup.json review records 48 further corrections to numerical solver, integration and tolerance messages. All named review tools were rerun. The catalog retains 109 lint warnings and 4,057 unique machine drafts requiring semantic review. No Weblate submission was made.

## File and filesystem follow-up

The file-followup.json review records 81 corrections to file operations, application packaging, UI labels and code examples. Code options such as -file and -string are preserved. Full-catalog lint now reports 112 warnings and no errors. Format sequence and numeric literal checks passed. The catalog still contains 3,976 unique machine drafts requiring semantic review and has not been submitted to Weblate.

## Graphics terminology follow-up

The graphics-followup.json review records 79 corrections to figure, plotting, graphics object and UI messages. Format and numeric checks passed. Full-catalog lint reports 112 warnings and no errors. There are 3,897 unique machine drafts still requiring semantic review. No Weblate submission was made.

## Editor and command-line follow-up

The editor-followup.json review records 67 corrections to debugging, editor and workspace messages. A further six corrections in cli-flag-followup.json preserve command-line options. A catalog-wide comparison of double-dash flags now finds no mismatches. All named review tools ran, and format and numeric checks passed. Full-catalog lint reports 109 warnings and no errors. There remain 3,824 unique machine drafts requiring semantic review. No Weblate submission was made.

## Array and data-type follow-up

The array-followup.json review records 79 corrections to array validation, numeric types and control-system terminology. Some revise earlier overrides. All named review tools ran. Format and numeric checks passed. Full-catalog lint reports 109 warnings and no errors. There remain 3,745 unique machine drafts requiring semantic review. No Weblate submission was made.

## Text processing follow-up

The text-followup.json review records 57 corrections to string, encoding and text-validation messages. Code identifiers and version patterns are preserved. All named review tools ran. Format and numeric checks passed. Full-catalog lint reports 110 warnings and no errors. There remain 3,690 unique machine drafts requiring semantic review. No Weblate submission was made.
