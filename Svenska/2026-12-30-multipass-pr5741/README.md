# Multipass PR 5741

Felmeddelandet fick tidigare ett engelskt enum-namn direkt från vm_action.dart. Svenska ARB använder nu ICU-select för att formulera fel för varje åtgärd. Massåtgärdens feltext, dokumentationslänken och några gränssnittstexter förtydligades också.

Flutter gen-l10n lyckades med originalets engelska mall. Ett Flutter-test verifierade alla sju åtgärder och massåtgärdsmeddelandet. Testfil och pubspec sparades i validation/. Fullständig Multipass-körning gjordes inte.

l10n-lint, svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes. l10n-lint rapporterade falska platshållarfel för ICU-select i den syntetiska PO-filen. Den genererade Dart-koden och testet verifierade de faktiska parametrarna.
