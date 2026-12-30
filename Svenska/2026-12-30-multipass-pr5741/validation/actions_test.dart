import 'package:flutter_test/flutter_test.dart';
import '../lib/l10n/app_localizations_sv.dart';

void main() {
  test('Swedish VM action errors', () {
    final l10n = AppLocalizationsSv();
    final expected = <String, String>{
      'start': 'starta vm',
      'stop': 'stoppa vm',
      'suspend': 'försätta vm i viloläge',
      'restart': 'starta om vm',
      'delete': 'ta bort vm',
      'recover': 'återställa vm',
      'edit': 'redigera vm',
    };
    for (final entry in expected.entries) {
      expect(l10n.vmActionNotificationError(entry.key, 'vm', 'fel'),
          'Det gick inte att ${entry.value}: fel');
    }
    expect(l10n.bulkActionError('starta', 'vm', 'fel'),
        'Åtgärden ”starta” misslyckades för vm: fel');
  });
}
