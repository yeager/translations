/* spider.rs
 *
 * Copyright 2026 Will Warner
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program.  If not, see <https://www.gnu.org/licenses/>.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

use super::*;

pub struct Spider {}

common::range_array!(TABLEAU, 0, 10);
common::range_array!(FOUNDATION, 10, 18);
common::range_array!(STOCK, 18, 23);

impl Game for Spider {
    fn new_game(game_board: &GameBoard) -> Self {
        let mut cards = Vec::new();
        for _ in 0..4 {
            let cards_len = cards.len();
            renderer::create_cards(&mut cards);
            for _ in cards_len..(cards_len + 26) {
                cards.remove(cards_len);
            }
        }
        let mut n_cards = cards.len() as i32;

        for i in 0..10 {
            let card_stack = CardStack::new(StackType::Tableau, true);

            let cards_needed;
            if i < 4 {
                cards_needed = 5
            } else {
                cards_needed = 4
            }
            for j in 0..(cards_needed + 1) {
                let random_card = glib::random_int_range(0, n_cards) as usize;
                if let Some(card) = cards.get(random_card) {
                    card_stack.add_card(&card);
                    if j < cards_needed {
                        card.flip()
                    }
                    card_stack.add_drag_to_card(&card);
                    cards.remove(random_card);
                } else {
                    glib::g_error!("solitaire", "Failed to get card");
                }
                n_cards -= 1;
            }

            game_board.add(&card_stack, i, 0, 1, 4);

            card_stack.enable_drop();
        }

        for i in 0..8 {
            let card_stack = CardStack::new(StackType::Foundation, false);
            game_board.add_float(&card_stack, i as f64 / 2.0, 5.0, 1.0, 1.0);
        }

        for i in 0..5 {
            let stock = CardStack::new(StackType::Stock, false);
            stock.set_use_press(true);
            for _ in 0..10 {
                let random_card = glib::random_int_range(0, n_cards) as usize;
                if let Some(card) = cards.get(random_card) {
                    stock.add_card(&card);
                    card.flip();
                    stock.add_drag_to_card(&card);
                    cards.remove(random_card);
                } else {
                    glib::g_error!("solitaire", "Failed to get card from game_board");
                }
                n_cards -= 1;
            }
            game_board.add_float(&stock, (i as f64 / 2.0) + 7.0, 5.0, 1.0, 1.0);
        }

        Self {}
    }

    fn verify_drag(&self, bottom_card: &Card, from_stack: &CardStack) -> bool {
        if !bottom_card.is_face_up() || FOUNDATION.contains(&from_stack.index()) {
            return false;
        }
        if TABLEAU.contains(&from_stack.index()) {
            return common::check_upwards(from_stack, bottom_card, |card, above| {
                above.is_same_suit(&card) && card.is_one_rank_above(&above)
            });
        }
        true
    }

    fn verify_drop(&self, transfer_stack: &TransferCardStack, to_stack: &CardStack) -> bool {
        if TABLEAU.contains(&to_stack.index()) {
            if to_stack.is_empty() {
                return true;
            }
            let bottom_card = transfer_stack.first_card();
            let to_card = to_stack.last_card().unwrap();
            if to_card.is_one_rank_above(&bottom_card) {
                return true;
            }
        }
        false
    }

    fn drag_completed(
        &self,
        origin_stack: &CardStack,
        destination_stack: &CardStack,
        move_: &mut runtime::Move,
    ) {
        if TABLEAU.contains(&origin_stack.index())
            && let Some(last_card) = origin_stack.last_card()
            && !last_card.is_face_up()
        {
            move_.flip_index = Some(origin_stack.n_cards() - 1);
            last_card.flip();
        }

        if TABLEAU.contains(&destination_stack.index())
            && destination_stack.last_card().unwrap().rank() == "ace"
            && let Some(card_index) =
                common::check_up_to(destination_stack, "king", |card, above| {
                    above.is_same_suit(&card) && card.is_one_rank_above(&above)
                })
        {
            let mut first_open_foundation = None;
            for i in 0..8 {
                let stack = runtime::get_stack(FOUNDATION[i]).unwrap();
                if stack.is_empty() {
                    first_open_foundation = Some(stack);
                    break;
                }
            }
            let first_open_foundation = first_open_foundation.unwrap();
            let mut to_foundation = runtime::create_move(
                destination_stack.index(),
                card_index,
                first_open_foundation.index(),
                MoveInstruction::None,
            );
            runtime::perform_move_with_stacks(
                &mut to_foundation,
                destination_stack,
                &first_open_foundation,
            );
            self.drag_completed(
                &destination_stack,
                &first_open_foundation,
                &mut to_foundation,
            );
            runtime::add_to_history(to_foundation);
        }
    }

    fn pre_undo_drag(
        &self,
        prev_origin_stack: &CardStack,
        _prev_destination_stack: &CardStack,
        move_: &mut runtime::Move,
    ) {
        if TABLEAU.contains(&prev_origin_stack.index())
            && let Some(flip_index) = move_.flip_index
        {
            prev_origin_stack.get_card(flip_index).unwrap().flip();
        }
    }

    fn card_double_click(&self, _card: &Card, _card_stack: &CardStack) {}

    fn stack_click(&self, stack: &CardStack) -> bool {
        if STOCK.contains(&stack.index()) {
            if stack.is_empty() {
                return false;
            }
            let mut move_ = runtime::create_move(
                stack.index(),
                TABLEAU[0],
                TABLEAU[9],
                MoveInstruction::Distribute,
            );
            move_.flip_index = Some(0);
            let tableau = runtime::get_stack(TABLEAU[9]).unwrap();
            runtime::perform_move_with_stacks(&mut move_, stack, &tableau);
            self.drag_completed(&stack, &tableau, &mut move_);
            runtime::add_to_history(move_);
            return true;
        }
        false
    }

    fn move_generator(&self) -> Box<dyn FnMut(&mut solver::State)> {
        Box::new(generate_solver_moves)
    }

    fn is_won_fn(&self) -> Box<dyn FnMut(&mut solver::State) -> bool> {
        Box::new(is_won)
    }
}

fn is_won(state: &mut solver::State) -> bool {
    for i in 0..8 {
        let stack = state.get_stack(FOUNDATION[i]);
        if let None = stack.last() {
            // If one of the foundations is empty, the game is not won
            return false;
        }
    }
    true
}

fn generate_solver_moves(state: &mut solver::State) {
    fn get_priority(state: &mut solver::State) -> usize {
        let mut outs = 0; // outs = number of cards that are out (in foundations)
        for (_i, outpile) in state.get_stacks(&FOUNDATION) {
            if !outpile.is_empty() {
                outs += 1;
            }
        }
        for (_i, tableau) in state.get_stacks(&TABLEAU) {
            if tableau.is_empty() {
                outs += 1;
            }
        }
        outs
    }

    fn onmove(move_option: &mut runtime::Move, state: &mut solver::State, undo: bool) {
        if TABLEAU.contains(&move_option.origin_stack) {
            let origin = state.get_stack_mut(move_option.origin_stack);
            if undo {
                if let Some(flip_index) = move_option.flip_index {
                    let card = origin.get_mut(flip_index).unwrap();
                    solver::flip(card);
                }
            } else {
                if let Some(last_card) = origin.last_mut()
                    && solver::is_flipped(last_card)
                {
                    solver::flip(last_card);
                    move_option.flip_index = Some(origin.len() - 1);
                }
            }
        }
    }

    fn try_tableau_move(
        move_: runtime::Move,
        from_stack: &Vec<u8>,
        state: &mut solver::State,
        rank: usize,
    ) {
        state.try_move(move_, rank, get_priority, onmove);

        let from_last = from_stack.last().unwrap();
        let destination_stack = state.get_stack(move_.destination_stack);

        if solver::card_rank(from_last) == "ace"
            && solver::is_same_suit(from_last, destination_stack.last().unwrap())
            && let Some(card_index) =
                common::solver_check_up_to(destination_stack, "king", |card, ontop| {
                    solver::is_same_suit(ontop, card) && solver::is_one_rank_above(ontop, card)
                })
        {
            let mut first_open_foundation = None;
            for i in 0..8 {
                let stack = state.get_stack(FOUNDATION[i]);
                if stack.is_empty() {
                    first_open_foundation = Some(FOUNDATION[i]);
                    break;
                }
            }

            let first_open_foundation = first_open_foundation.unwrap();
            let to_foundation = runtime::create_move(
                move_.destination_stack,
                card_index,
                first_open_foundation,
                MoveInstruction::None,
            );

            state.try_move_combo(
                &mut [move_, to_foundation],
                rank + 100,
                get_priority,
                onmove,
            );
        }
    }

    let mut first_empty_stack: Option<usize> = None;
    for (i, tableau_stack) in state.get_stacks(&TABLEAU) {
        if tableau_stack.is_empty() {
            first_empty_stack = Some(i);
            break;
        }
    }

    for (i, from_stack) in state.get_stacks(&TABLEAU) {
        let from_len = from_stack.len();

        for from_card_i in 0..from_len {
            let from_card = from_stack[from_card_i];

            if solver::is_flipped(&from_card) {
                continue;
            }

            if !common::solver_check_upwards(&from_stack, from_card_i, from_len, |card, last| {
                solver::is_same_suit(last, card) && solver::is_one_rank_above(card, last)
            }) {
                continue;
            }

            for (j, to_card, _card_index) in state.get_stacks_top(&TABLEAU) {
                if j == i {
                    continue;
                }

                if solver::is_one_rank_above(&from_card, &to_card) {
                    if from_card_i == 0 {
                        try_tableau_move(
                            runtime::create_move(i, from_card_i, j, MoveInstruction::None),
                            &from_stack,
                            state,
                            30,
                        );
                        continue;
                    }

                    let below_from_card = &from_stack[from_card_i - 1];
                    let rank_add = if solver::is_flipped(&below_from_card) {
                        20
                    } else {
                        0
                    }; // does the move flip a card?

                    if solver::is_same_suit(&from_card, &to_card)
                        && !solver::is_same_suit(&from_card, &below_from_card)
                        && !solver::is_one_rank_above(&below_from_card, &from_card)
                    {
                        try_tableau_move(
                            runtime::create_move(i, from_card_i, j, MoveInstruction::None),
                            &from_stack,
                            state,
                            45 + rank_add,
                        );
                    } else {
                        try_tableau_move(
                            runtime::create_move(i, from_card_i, j, MoveInstruction::None),
                            &from_stack,
                            state,
                            1 + rank_add,
                        );
                    }
                }
            }

            if first_empty_stack.is_some() {
                if from_card_i == 0 {
                    continue;
                }
                if solver::is_flipped(&from_stack[from_card_i - 1]) {
                    // does the move flip a card?
                    state.try_move(
                        runtime::create_move(
                            i,
                            from_card_i,
                            first_empty_stack.unwrap(),
                            MoveInstruction::None,
                        ),
                        40,
                        get_priority,
                        onmove,
                    );
                } else {
                    state.try_move(
                        runtime::create_move(
                            i,
                            from_card_i,
                            first_empty_stack.unwrap(),
                            MoveInstruction::None,
                        ),
                        1,
                        get_priority,
                        onmove,
                    );
                }
            }
        }
    }

    for (i, stack) in state.get_stacks(&STOCK) {
        if !stack.is_empty() {
            let mut move_ =
                runtime::create_move(i, TABLEAU[0], TABLEAU[9], MoveInstruction::Distribute);

            move_.flip_index = Some(0);
            state.try_move(move_, 5, get_priority, solver::no_onmove);
            return;
        }
    }
}
