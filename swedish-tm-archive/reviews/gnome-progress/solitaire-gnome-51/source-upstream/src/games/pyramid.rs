/* pyramid.rs
 *
 * Copyright 2025-2026 Will Warner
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

pub struct Pyramid {}

const WASTE: usize = 28;
const STOCK: usize = 29;
const FOUNDATION: usize = 30;
common::range_array!(PYRAMIDS, 0, 27);
const ROW_STARTS: &[usize] = &[0, 1, 3, 6, 10, 15, 21];

impl Game for Pyramid {
    fn new_game(game_board: &GameBoard) -> Self {
        let mut cards = Vec::new();
        renderer::create_cards(&mut cards);
        let mut n_cards = cards.len() as i32;
        for i in 0..7 {
            let offset = (6 - i) as f64 / 2.0;
            let row = i as f64 / 2.0;
            for j in 0..(i + 1) {
                let card_stack = CardStack::new(StackType::Pyramid, false);
                let random_card = glib::random_int_range(0, n_cards) as usize;
                let card = &cards[random_card];
                card_stack.add_card(&card);
                card_stack.add_drag_to_card(&card);
                card_stack.set_use_press(true);
                cards.remove(random_card);
                n_cards -= 1;

                game_board.add_float(&card_stack, offset + j as f64, row, 1.0, 1.0);
            }
        }

        let waste = CardStack::new(StackType::Waste, false);
        waste.set_use_press(true);
        game_board.add(&waste, 1, 0, 1, 1);

        let stock = CardStack::new(StackType::Stock, false);
        stock.set_use_press(true);
        while n_cards > 0 {
            let random_card = glib::random_int_range(0, n_cards) as usize;
            let card = &cards[random_card];
            stock.add_card(&card);
            card.set_use_double_press(true);
            cards.remove(random_card);
            n_cards -= 1;
        }
        game_board.add(&stock, 0, 0, 1, 1);

        let foundation = CardStack::new(StackType::Foundation, false);
        game_board.add(&foundation, 6, 0, 1, 1);

        Self {}
    }

    fn verify_drag(&self, _bottom_card: &Card, from_stack: &CardStack) -> bool {
        let stack_index = from_stack.index();
        if stack_index == WASTE {
            return true;
        } else if stack_index < 28 {
            return is_legal_pyramid(from_stack.index(), 0);
        }
        false
    }

    fn verify_drop(&self, transfer_stack: &TransferCardStack, to_stack: &CardStack) -> bool {
        let stack_index = to_stack.index();
        if let Some(top_card) = to_stack.last_card() {
            let bottom_card = transfer_stack.first_card();
            if stack_index == STOCK || stack_index == WASTE {
                return (top_card.card_id() % 13) + (bottom_card.card_id() % 13) == 11;
            }
            if stack_index < 28 {
                if (top_card.card_id() % 13) + (bottom_card.card_id() % 13) == 11 {
                    return is_legal_pyramid(to_stack.index(), transfer_stack.origin());
                }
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
        if move_.instruction == MoveInstruction::None
            && destination_stack.index() != FOUNDATION
            && origin_stack.index() != STOCK
        {
            let foundation = runtime::get_stack(FOUNDATION).unwrap();
            let mut move_ = runtime::create_move(
                destination_stack.index(),
                destination_stack.n_cards() - 2,
                FOUNDATION,
                MoveInstruction::None,
            );
            runtime::perform_move_with_stacks(&mut move_, destination_stack, &foundation);
        }
        for stack in [origin_stack, destination_stack] {
            if stack.index() < 28 {
                stack.set_visible(false);
            }
        }
    }

    fn pre_undo_drag(
        &self,
        prev_origin_stack: &CardStack,
        prev_destination_stack: &CardStack,
        move_: &mut runtime::Move,
    ) {
        if move_.instruction == MoveInstruction::None
            && prev_destination_stack.index() != FOUNDATION
            && prev_origin_stack.index() != STOCK
        {
            let foundation = runtime::get_stack(FOUNDATION).unwrap();
            let mut move_ = runtime::create_move(
                FOUNDATION,
                foundation.n_cards() - 2,
                prev_destination_stack.index(),
                MoveInstruction::None,
            );
            runtime::perform_move_with_stacks(&mut move_, &foundation, prev_destination_stack);
        }
        for stack in [prev_origin_stack, prev_destination_stack] {
            if stack.index() < 28 {
                stack.set_visible(true);
            }
        }
    }

    fn card_double_click(&self, _card: &Card, _card_stack: &CardStack) {}

    fn stack_click(&self, card_stack: &CardStack) -> bool {
        let stack_index = card_stack.index();
        if stack_index == STOCK {
            common::stock_click(card_stack, STOCK, WASTE, 2, MoveInstruction::Turn);
            return true;
        } else if let Some(card) = card_stack.last_card()
            && card.rank() == "king"
            && is_legal_pyramid(stack_index, 0)
        {
            let mut move_ = runtime::create_move(
                stack_index,
                card_stack.n_cards() - 1,
                FOUNDATION,
                MoveInstruction::None,
            );
            let foundation = runtime::get_stack(FOUNDATION).unwrap();
            runtime::perform_move_with_stacks(&mut move_, card_stack, &foundation);
            self.drag_completed(card_stack, &foundation, &mut move_);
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

fn is_legal_pyramid(index: usize, consider_full: usize) -> bool {
    let mut in_row: Option<usize> = None;
    let mut row: Option<usize> = None;
    for i in (0..7).rev() {
        let row_start = ROW_STARTS[i];
        if index >= row_start {
            row = Some(i);
            in_row = Some(index - row_start);
            break;
        }
    }
    let (row, in_row) = (row.unwrap(), in_row.unwrap());
    if row == 6 {
        return true;
    }
    let above = ROW_STARTS[row + 1] + in_row;
    for index in [above, above + 1] {
        if !runtime::get_stack(index).unwrap().is_empty() || consider_full == index {
            return false;
        }
    }
    true
}

fn is_won(state: &mut solver::State) -> bool {
    for (_, pyramid) in state.get_stacks(&PYRAMIDS) {
        if pyramid.len() != 0 {
            return false;
        }
    }

    true
}

fn generate_solver_moves(state: &mut solver::State) {
    fn get_priority(state: &mut solver::State) -> usize {
        state.get_stack(FOUNDATION).len()
    }

    fn pyramid_onmove(move_option: &mut runtime::Move, state: &mut solver::State, undo: bool) {
        let destination = move_option.destination_stack;

        if destination != FOUNDATION && move_option.origin_stack != STOCK {
            let mut move_ = if undo {
                runtime::create_move(
                    FOUNDATION,
                    state.get_stack(FOUNDATION).len() - 2,
                    destination,
                    MoveInstruction::None,
                )
            } else {
                runtime::create_move(
                    destination,
                    state.get_stack(destination).len() - 2,
                    FOUNDATION,
                    MoveInstruction::None,
                )
            };

            state.perform_move(&mut move_, false);
        }
    }

    let stock = state.get_stack_owned(STOCK);

    if !stock.is_empty() {
        state.try_move(
            runtime::create_move(STOCK, stock.len() - 1, WASTE, MoveInstruction::None),
            5,
            get_priority,
            solver::no_onmove,
        );
    }

    let mut legal_pyramids = Vec::new();

    {
        let mut last_empty = false;
        let mut row_start_i = 0;

        for (i, pyramid) in state.get_stacks(&PYRAMIDS) {
            if row_start_i != 6 {
                let next_row_start_i = row_start_i + 1;

                if i == ROW_STARTS[next_row_start_i] {
                    row_start_i = next_row_start_i;
                }
            }

            if row_start_i == 6 {
                legal_pyramids.push(i);
                continue;
            }

            let row_start = ROW_STARTS[row_start_i];
            let is_empty = pyramid.is_empty();

            if is_empty && last_empty && i != row_start {
                let last = i - 1;
                let in_row = last - row_start;
                let last_row_start = ROW_STARTS[row_start_i - 1];

                legal_pyramids.push(last_row_start + in_row);
            }

            last_empty = is_empty;
        }
    }

    legal_pyramids.push(WASTE);
    legal_pyramids.push(STOCK);

    let tops = state.get_stacks_top(&legal_pyramids);
    let n_tops = tops.len();
    let mut tops_i = 1;

    for (i, from_card, card_index) in &tops {
        // from pyramid and waste
        if solver::card_rank(&from_card) == "king" {
            state.try_move(
                runtime::create_move(*i, *card_index, FOUNDATION, MoveInstruction::None),
                25,
                get_priority,
                solver::no_onmove,
            );
            continue;
        }

        for vec_i in tops_i..n_tops {
            let (to_i, to_card, _) = tops[vec_i];

            if (to_card % 13) + (from_card % 13) == 11 {
                if *i == WASTE {
                    state.try_move(
                        runtime::create_move(*i, *card_index, to_i, MoveInstruction::None),
                        10,
                        get_priority,
                        pyramid_onmove,
                    );
                } else {
                    state.try_move(
                        runtime::create_move(*i, *card_index, to_i, MoveInstruction::None),
                        25,
                        get_priority,
                        pyramid_onmove,
                    );
                }
            }
        }

        tops_i += 1;
    }

    let waste = state.get_stack(WASTE);
    if !waste.is_empty() && stock.is_empty() {
        state.try_move(
            runtime::create_move(WASTE, 0, STOCK, MoveInstruction::Turn),
            100,
            get_priority,
            solver::no_onmove,
        );
    }
}
