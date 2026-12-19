<?php

/*
 * rules.php
 * Copyright (c) 2023 james@firefly-iii.org
 *
 * This file is part of Firefly III (https://github.com/firefly-iii).
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU Affero General Public License as
 * published by the Free Software Foundation, either version 3 of the
 * License, or (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU Affero General Public License for more details.
 *
 * You should have received a copy of the GNU Affero General Public License
 * along with this program.  If not, see <https://www.gnu.org/licenses/>.
 */

declare(strict_types=1);

return array (
  'main_message' => 'Åtgärden ”:action” i regeln ”:rule” kunde inte tillämpas på transaktionen #:group: :error',
  'find_or_create_tag_failed' => 'Kunde inte hitta eller skapa etiketten ":tag"',
  'is_reconciled' => 'Transaktionen är avstämd och kan därför inte ändras',
  'tag_already_added' => 'Etiketten ":tag" är redan kopplad till den här transaktionen',
  'inspect_transaction' => 'Granska transaktionen ":title" i Firefly III',
  'inspect_rule' => 'Granska regeln ":title" i Firefly III',
  'journal_other_user' => 'Transaktionen tillhör inte den här användaren',
  'no_such_journal' => 'Den här transaktionen finns inte',
  'journal_already_no_budget' => 'Den här transaktionen saknar budget och kan därför inte tas bort',
  'journal_already_no_category' => 'Transaktionen saknade kategori och kan därför inte tas bort',
  'journal_already_no_notes' => 'Transaktionen saknar anteckningar som kan tas bort',
  'journal_not_found' => 'Firefly III kan inte hitta den begärda transaktionen',
  'split_group' => 'Firefly III kan inte utföra åtgärden på en transaktion med flera deltransaktioner',
  'is_already_withdrawal' => 'Den här transaktionen är redan ett uttag',
  'is_already_deposit' => 'Den här transaktionen är redan en insättning',
  'is_already_transfer' => 'Den här transaktionen är redan en överföring',
  'no_destination' => 'Kunde inte hitta eller skapa destinationskontot ":name"',
  'is_not_transfer' => 'Denna transaktion är inte en överföring',
  'complex_error' => 'Något gick snett. Vi beklagar. Kontrollera Firefly III-loggarna',
  'no_valid_opposing' => 'Konverteringen misslyckades eftersom det inte finns något giltigt motsatt konto med namnet ”:account”',
  'new_notes_empty' => 'Anteckningarna som ska anges är tomma',
  'invalid_date' => 'Datumet i den här regeln är ogiltigt.',
  'unsupported_transaction_type_withdrawal' => 'Firefly III kan inte konvertera typen ”:type” till ett uttag',
  'unsupported_transaction_type_deposit' => 'Firefly III kan inte konvertera typen ”:type” till en insättning',
  'unsupported_transaction_type_transfer' => 'Firefly III kan inte konvertera typen ”:type” till en överföring',
  'already_has_source_asset' => 'Transaktionen har redan ”:name” som tillgångskonto på källsidan',
  'already_has_destination_asset' => 'Transaktionen har redan ”:name” som tillgångskonto på mottagarsidan',
  'already_has_destination' => 'Transaktionen har redan ”:name” som destinationskonto',
  'already_has_source' => 'Transaktionen har redan ”:name” som källkonto',
  'already_linked_to_subscription' => 'Transaktionen är redan länkad till prenumerationen ”:name”',
  'already_linked_to_category' => 'Transaktionen är redan länkad till kategorin ":name"',
  'already_linked_to_budget' => 'Transaktionen är redan länkad till budgeten ":name"',
  'cannot_find_subscription' => 'Firefly III hittar inte prenumerationen ”:name”',
  'no_notes_to_move' => 'Transaktionen saknar anteckningar att flytta till beskrivningsfältet',
  'no_tags_to_remove' => 'Transaktionen har inga etiketter att ta bort',
  'not_withdrawal' => 'Transaktionen är inte ett uttag',
  'not_deposit' => 'Transaktionen är inte en insättning',
  'cannot_find_tag' => 'Firefly III kan inte hitta etiketten ":tag"',
  'cannot_find_asset' => 'Firefly III hittar inte tillgångskontot ”:name”',
  'cannot_find_accounts' => 'Firefly III hittar varken källkontot eller destinationskontot',
  'cannot_find_source_transaction' => 'Firefly III hittar inte källtransaktionen',
  'cannot_find_destination_transaction' => 'Firefly III hittar inte transaktionen på mottagarsidan',
  'cannot_find_source_transaction_account' => 'Firefly III hittar inte källkontot för transaktionen',
  'cannot_find_destination_transaction_account' => 'Firefly III hittar inte destinationskontot för transaktionen',
  'cannot_find_piggy' => 'Firefly III hittar ingen spargris som heter ”:name”',
  'no_link_piggy' => 'Transaktionens konton är inte kopplade till spargrisen, så ingen åtgärd utförs',
  'already_linked' => 'Transaktionen är redan kopplad till spargrisen ”:name”',
  'cannot_unlink_tag' => 'Etiketten ”:tag” är inte kopplad till den här transaktionen',
  'cannot_find_budget' => 'Firefly III kan inte hitta budgeten ":name"',
  'cannot_find_category' => 'Firefly III kan inte hitta kategorin ":name"',
  'cannot_set_budget' => 'Firefly III kan inte ange budgeten ”:name” för en transaktion av typen ”:type”',
  'journal_invalid_amount' => 'Firefly III kan inte ange beloppet ”:amount” eftersom det inte är ett giltigt tal.',
  'cannot_remove_zero_piggy' => 'Det går inte att ta bort noll från spargrisen ”:name”',
  'cannot_remove_from_piggy' => 'Det går inte att ta bort :amount från spargrisen ”:name”',
  'cannot_add_zero_piggy' => 'Det går inte att lägga till noll i spargrisen ”:name”',
  'cannot_add_to_piggy' => 'Det går inte att lägga till :amount i spargrisen ”:name”',
);
