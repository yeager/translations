/* tri_peaks.rs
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

pub struct TriPeaks {}

const WASTE: usize = 28;
const STOCK: usize = 29;

impl Game for TriPeaks {
    fn new_game(game_board: &GameBoard) -> Self {
        let mut cards = Vec::new();
        renderer::create_cards(&mut cards);
        let mut n_cards = cards.len() as i32;
        let mut add_pyramid = |col: f64, row: f64, flip: bool| {
            let card_stack = CardStack::new(StackType::Pyramid, false);
            let random_card = glib::random_int_range(0, n_cards) as usize;
            let card = &cards[random_card];
            card_stack.add_card(&card);
            if flip {
                card.flip()
            }
            card_stack.add_drag_to_card(&card);
            card.set_use_double_press(true);
            cards.remove(random_card);
            n_cards -= 1;

            game_board.add_float(&card_stack, col, row, 1.0, 1.0);
        };
        for i in 1..4 {
            add_pyramid((3.0 * (i as f64)) - 1.5, 1.0, true);
        }
        for i in 0..3 {
            let offset = (i as f64) * 3.0;
            for j in 1..3 {
                add_pyramid(offset + (j as f64), 1.5, true);
            }
        }
        for i in 1..10 {
            add_pyramid((i as f64) - 0.5, 2.0, true);
        }
        for i in 0..10 {
            add_pyramid(i as f64, 2.5, false);
        }

        let waste = CardStack::new(StackType::Waste, false);
        waste.enable_drop();
        game_board.add(&waste, 1, 0, 1, 1);

        let stock = CardStack::new(StackType::Stock, false);
        stock.set_use_press(true);
        while n_cards > 0 {
            let random_card = glib::random_int_range(0, n_cards) as usize;
            let card = &cards[random_card];
            stock.add_card(&card);
            card.flip();
            stock.add_drag_to_card(&card);
            cards.remove(random_card);
            n_cards -= 1;
        }
        game_board.add(&stock, 0, 0, 1, 1);

        Self {}
    }
    fn verify_drag(&self, bottom_card: &Card, _from_stack: &CardStack) -> bool {
        bottom_card.is_face_up()
    }

    fn verify_drop(&self, transfer_stack: &TransferCardStack, to_stack: &CardStack) -> bool {
        if to_stack.index() == WASTE {
            if to_stack.is_empty() {
                return false;
            }
            let top_card = to_stack.last_card().unwrap();
            let bottom_card = transfer_stack.first_card();
            fn check_cards(card1: &Card, card2: &Card) -> bool {
                card1.is_one_rank_above(card2)
                    || (((card1.card_id() % 13) == 0) && ((card2.card_id() % 13) == 12))
            }
            if check_cards(&bottom_card, &top_card) || check_cards(&top_card, &bottom_card) {
                return true;
            }
        }
        false
    }

    fn drag_completed(
        &self,
        origin_stack: &CardStack,
        _destination_stack: &CardStack,
        _move: &mut runtime::Move,
    ) {
        fn try_flip(stack: &CardStack, above: usize) {
            if above == usize::MAX {
                return;
            }
            if stack.first_card().is_some() {
                return;
            }
            if stack
                .next_sibling()
                .unwrap()
                .downcast::<CardStack>()
                .unwrap()
                .first_card()
                .is_none()
            {
                runtime::get_stack(above)
                    .expect(&format!("tri_peaks: couldn't get pyramid {above}"))
                    .face_up_top_card();
            }
        }

        if origin_stack.index() < 28 {
            get_gameboard().send_to_back(origin_stack);
            origin_stack.set_can_target(false); // Force GTK to consider other stacks for dragging
            let num = origin_stack.index();

            if let Some(prev) = origin_stack.prev_sibling() {
                let prev = prev.downcast::<CardStack>().unwrap();
                let above = get_above(prev.index());
                try_flip(&prev, above);
            }

            if !(num == 27 || num == 17 || num == 8 || num == 6 || num == 4) {
                let above = get_above(num);
                try_flip(origin_stack, above);
            }
        }
    }

    fn pre_undo_drag(
        &self,
        origin_stack: &CardStack,
        _dropped_stack: &CardStack,
        _move: &mut runtime::Move,
    ) {
        fn try_unflip(stack: &CardStack, above: usize) {
            if above == usize::MAX {
                return;
            }
            if stack.first_card().is_some() {
                return;
            }
            if stack
                .next_sibling()
                .unwrap()
                .downcast::<CardStack>()
                .unwrap()
                .first_card()
                .is_none()
            {
                runtime::get_stack(above)
                    .expect(&format!("tri_peaks: couldn't get pyramid {above}"))
                    .face_down_top_card();
            }
        }
        if origin_stack.index() < 28 {
            get_gameboard().reset_position(origin_stack);
            origin_stack.set_can_target(true);
            let num = origin_stack.index();

            if let Some(prev) = origin_stack.prev_sibling() {
                let prev = prev.downcast::<CardStack>().unwrap();
                let above = get_above(prev.index());
                try_unflip(&prev, above);
            }

            if !(num == 27 || num == 17 || num == 8 || num == 6 || num == 4) {
                let above = get_above(num);
                try_unflip(origin_stack, above);
            }
        }
    }

    fn card_double_click(&self, card: &Card, card_stack: &CardStack) {
        if card_stack.index() != WASTE && card.is_face_up() {
            let transfer_stack = card_stack.split_to_new_on(0);
            let to_stack = runtime::get_stack(WASTE).unwrap();

            if self.verify_drop(&transfer_stack, &to_stack) {
                let mut move_ = runtime::Move {
                    origin_stack: card_stack.index(),
                    origin_index: 0,
                    destination_stack: WASTE,
                    destination_index: to_stack.n_cards(),
                    instruction: MoveInstruction::None,
                    flip_index: None,
                };

                to_stack.merge_stack(&transfer_stack);
                self.drag_completed(&card_stack, &to_stack, &mut move_);
                runtime::add_to_history(move_);
            } else {
                card_stack.merge_stack(&transfer_stack);
            }
        }
    }

    fn stack_click(&self, card_stack: &CardStack) -> bool {
        if card_stack.index() == STOCK {
            if card_stack.is_empty() {
                return false;
            } else {
                let waste = runtime::get_stack(WASTE).unwrap();
                let mut move_ = runtime::create_move(
                    STOCK,
                    card_stack.n_cards() - 1,
                    WASTE,
                    MoveInstruction::Flip,
                );
                runtime::perform_move_with_stacks(&mut move_, card_stack, &waste);
                runtime::add_to_history(move_);
                return true;
            }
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
    for i in 0..3 {
        if !state.get_stack(i).is_empty() {
            return false;
        }
    }
    true
}

fn get_above(index: usize) -> usize {
    match index {
        3 => 0,
        5 => 1,
        7 => 2,
        9 => 3,
        10 => 4,
        12 => 5,
        13 => 6,
        15 => 7,
        16 => 8,
        18 => 9,
        19 => 10,
        20 => 11,
        21 => 12,
        22 => 13,
        23 => 14,
        24 => 15,
        25 => 16,
        26 => 17,
        _ => usize::MAX,
    }
}

fn generate_solver_moves(state: &mut solver::State) {
    fn get_priority(state: &mut solver::State) -> usize {
        let mut outs: usize = 0; // outs = number of cards that are out (in waste)
        for i in 0..28 {
            let pyramid = state.get_stack(i);
            if pyramid.is_empty() {
                outs += 1;
            }
        }
        outs = outs.saturating_sub(state.get_stack(WASTE).len() / 2);
        outs
    }

    fn onmove(move_option: &mut runtime::Move, state: &mut solver::State, _undo: bool) {
        fn try_flip(
            state: &mut solver::State,
            num: usize,
            above: usize,
            move_: &mut runtime::Move,
        ) {
            if above == usize::MAX {
                return;
            }
            let stack = state.get_stack(num);
            if stack.first().is_some() {
                return;
            }
            if state.get_stack(num + 1).is_empty() {
                let above = above;
                solver::flip(state.get_stack_mut(above).last_mut().unwrap());

                if let Some(flip) = move_.flip_index {
                    move_.flip_index = Some(flip + above);
                } else {
                    move_.flip_index = Some(above);
                }
            }
        }

        if move_option.origin_stack < 28 {
            let num = move_option.origin_stack;

            if !(num == 27 || num == 17 || num == 8 || num == 6 || num == 4) {
                let above = get_above(num);
                try_flip(state, num, above, move_option);
            }

            if num != 0 {
                let prev = num - 1;
                let above = get_above(prev);
                try_flip(state, prev, above, move_option);
            }
        }
    }
    fn check_cards(card1: &u8, card2: &u8) -> bool {
        solver::is_one_rank_above(card1, card2) || (((card1 % 13) == 0) && ((card2 % 13) == 12))
    }

    let waste = state.get_stack(WASTE).to_owned();
    if !waste.is_empty() {
        for i in 0..28 {
            let pyramid = state.get_stack(i);
            let waste_top = waste.last().unwrap();

            if !pyramid.is_empty() {
                let pyramid_card = pyramid[0];

                if !solver::is_flipped(&pyramid_card) {
                    if check_cards(&waste_top, &pyramid_card)
                        || check_cards(&pyramid_card, &waste_top)
                    {
                        // FIXME: check if we flipped any cards, and add that to the move's rank
                        state.try_move(
                            runtime::create_move(i, 0, WASTE, MoveInstruction::None),
                            5,
                            get_priority,
                            onmove,
                        );
                    }
                }
            }
        }
    }

    let stock = state.get_stack(STOCK);
    if !stock.is_empty() {
        state.try_move(
            runtime::create_move(STOCK, stock.len() - 1, WASTE, MoveInstruction::Flip),
            1,
            get_priority,
            solver::no_onmove,
        );
    }
}
