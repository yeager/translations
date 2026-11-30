/* test.rs
 * A test game implementation
 *
 * Copyright 2025 Will Warner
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

pub struct Test {}

const STOCK: usize = 0;
const WASTE: usize = 1;
const FOUNDATION: usize = 2;

impl Game for Test {
    fn new_game(game_board: &GameBoard) -> Self {
        let mut cards = Vec::new();
        renderer::create_cards(&mut cards);
        cards.sort_by(|a, b| a.card_id().cmp(&b.card_id()));
        let stock = CardStack::new(StackType::Stock, false);
        for _ in 0..52 {
            let card = &cards[0];
            card.flip_to_back();
            card.set_use_double_press(true);
            stock.add_card(&card);
            stock.add_drag_to_card(&card);
            cards.remove(0);
        }
        stock.set_use_press(true);
        game_board.add(&stock, 0, 0, 1, 1);
        let waste = CardStack::new(StackType::Waste, false);
        game_board.add(&waste, 1, 0, 1, 1);
        let foundation = CardStack::new(StackType::Foundation, false);
        foundation.enable_drop();
        game_board.add(&foundation, 0, 1, 1, 1);
        Self {}
    }

    fn verify_drag(&self, bottom_card: &Card, _from_stack: &CardStack) -> bool {
        if bottom_card.is_face_up() {
            true
        } else {
            false
        }
    }

    fn verify_drop(&self, transfer_stack: &TransferCardStack, to_stack: &CardStack) -> bool {
        let bottom_card = transfer_stack.first_card();
        if to_stack.index() == WASTE {
            if let Some(top_card) = to_stack.last_card() {
                top_card.is_one_rank_above(&bottom_card)
            } else if bottom_card.rank() == "king" {
                true
            } else {
                false
            }
        } else if to_stack.index() == FOUNDATION {
            if let Some(top_card) = to_stack.last_card() {
                bottom_card.is_one_rank_above(&top_card)
            } else if bottom_card.rank() == "ace" {
                true
            } else {
                false
            }
        } else {
            false
        }
    }

    fn drag_completed(
        &self,
        _origin_stack: &CardStack,
        _destination_stack: &CardStack,
        _move: &mut runtime::Move,
    ) {
    }

    fn pre_undo_drag(
        &self,
        _previous_origin_stack: &CardStack,
        _previous_destination_stack: &CardStack,
        _move: &mut runtime::Move,
    ) {
    }

    fn card_double_click(&self, _card: &Card, card_stack: &CardStack) {
        if card_stack.index() == WASTE
            && let Some(top_card) = card_stack.last_card()
        {
            let mut perform_move = false;
            let foundation = runtime::get_stack(FOUNDATION).unwrap();
            if top_card.rank() == "ace" {
                perform_move = true
            } else if let Some(foundation_top) = &foundation.last_card()
                && top_card.is_one_rank_above(foundation_top)
            {
                perform_move = true
            }
            if perform_move {
                let mut move_ = runtime::create_move(
                    WASTE,
                    card_stack.n_cards() - 1,
                    FOUNDATION,
                    MoveInstruction::None,
                );
                runtime::perform_move_with_stacks(&mut move_, &card_stack, &foundation);
                self.drag_completed(&card_stack, &foundation, &mut move_);
                runtime::add_to_history(move_);
            }
        }
    }

    fn stack_click(&self, card_stack: &CardStack) -> bool {
        if card_stack.index() == STOCK
            && let Some(top_card) = card_stack.last_card()
        {
            let waste = runtime::get_stack(WASTE).unwrap();
            let mut move_ = runtime::create_move(
                STOCK,
                card_stack.n_cards() - 1,
                WASTE,
                MoveInstruction::Flip,
            );
            runtime::perform_move_with_stacks(&mut move_, card_stack, &waste);
            self.drag_completed(card_stack, &waste, &mut move_);
            runtime::add_to_history(move_);
            waste.add_drag_to_card(&top_card);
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
    if state.get_stack(FOUNDATION).len() > 51 {
        true
    } else {
        false
    }
}

fn generate_solver_moves(state: &mut solver::State) {
    fn get_priority(state: &mut solver::State) -> usize {
        state.get_stack(FOUNDATION).len()
    }

    // stock to waste moves
    let stock = state.get_stack_owned(STOCK);

    if let Some(top_stock) = stock.last() {
        if let Some(top_waste) = state.get_stack(WASTE).last()
            && solver::is_one_rank_above(&top_stock, &top_waste)
        {
            state.try_move(
                runtime::create_move(STOCK, stock.len() - 1, WASTE, MoveInstruction::Flip),
                2,
                get_priority,
                |_, _, _| {},
            );
        }
        if solver::card_rank(&top_stock) == "king" {
            state.try_move(
                runtime::create_move(STOCK, stock.len() - 1, WASTE, MoveInstruction::Flip),
                2,
                get_priority,
                |_, _, _| {},
            );
        }
    }
    // waste to foundation moves
    let waste = state.get_stack_owned(WASTE);

    if let Some(top_waste) = waste.last() {
        if let Some(top_foundation) = state.get_stack(FOUNDATION).last() {
            if solver::is_one_rank_above(&top_foundation, &top_waste) {
                state.try_move(
                    runtime::create_move(WASTE, waste.len() - 1, FOUNDATION, MoveInstruction::None),
                    1,
                    get_priority,
                    |_, _, _| {},
                );
            }
        }
        if solver::card_rank(&top_waste) == "ace" {
            state.try_move(
                runtime::create_move(WASTE, waste.len() - 1, FOUNDATION, MoveInstruction::None),
                1,
                get_priority,
                |_, _, _| {},
            );
        }
    }
}
