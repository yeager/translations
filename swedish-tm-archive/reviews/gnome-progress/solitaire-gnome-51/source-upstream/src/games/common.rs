/* common.rs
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

/// Checks if the non empty stacks all have the desired rank for the bottom card
pub fn non_empty_have_rank(stacks: &[usize], n_full_stacks: u32, bottom_rank: &str) -> bool {
    let mut n_good_stacks = 0;
    for index in stacks {
        let stack = runtime::get_stack(*index).unwrap();
        if !stack.is_empty() {
            if stack.first_card().unwrap().rank() == bottom_rank {
                n_good_stacks += 1;
            } else {
                return false;
            }
        }
    }
    n_good_stacks == n_full_stacks
}

pub fn stock_click(
    stack: &CardStack,
    stock: usize,
    waste: usize,
    n_redeals: u8,
    move_type: MoveInstruction,
) {
    if stack.is_empty() {
        let waste_stack = runtime::get_stack(waste).unwrap();
        if waste_stack.is_empty() {
            return;
        }
        let deals_done = runtime::n_redeals();
        if deals_done >= n_redeals {
            return;
        }
        runtime::update_redeals(deals_done + 1);
        let mut move_ = runtime::create_move(waste, 0, stock, move_type);
        runtime::perform_move(&mut move_);
        runtime::add_to_history(move_);
    } else {
        let mut move_ = runtime::create_move(stock, stack.n_cards() - 1, waste, move_type);
        runtime::perform_move(&mut move_);
        runtime::add_to_history(move_);
    }
}

/// Put this into your pre_undo_drag if you are using stock_click
pub fn stock_click_pre_undo(move_: &runtime::Move, stock: usize, waste: usize) {
    if (move_.origin_stack != waste) || (move_.destination_stack != stock) {
        return;
    }
    let deals_done = runtime::n_redeals();
    runtime::update_redeals(deals_done - 1);
}

/// Checks for a condition with the cards above the top, until the bottom card is reached.
pub fn check_upwards<R: Fn(&Card, &Card) -> bool>(
    stack: &CardStack,
    bottom_card: &Card,
    rule: R,
) -> bool {
    let mut card = stack.last_card().unwrap();
    let mut last_card: Option<Card> = None;
    loop {
        if let Some(above) = last_card
            && !rule(&card, &above)
        {
            return false;
        }

        if &card == bottom_card {
            break;
        }
        last_card = Some(card.clone());
        card = card.prev_sibling().unwrap().downcast::<Card>().unwrap();
    }
    true
}

pub fn solver_check_upwards<R: Fn(&u8, &u8) -> bool>(
    stack: &Vec<u8>,
    bottom_card: usize,
    len: usize,
    rule: R,
) -> bool {
    let mut last_card: Option<&u8> = None;
    let mut card;
    for i in bottom_card..len {
        card = &stack[i];
        if let Some(last) = last_card
            && !rule(card, last)
        {
            return false;
        }

        last_card = Some(card);
    }
    true
}

/// Checks for a condition with the cards and returns the card index if the sequence ends with the given rank.
pub fn check_up_to<R: Fn(&Card, &Card) -> bool>(
    stack: &CardStack,
    rank: &str,
    rule: R,
) -> Option<usize> {
    let mut card = stack.last_card().unwrap();
    let mut last_card: Option<Card> = None;
    loop {
        if let Some(above) = last_card
            && !rule(&card, &above)
        {
            return None;
        }

        if card.rank() == rank {
            return Some(stack.card_pos(&card).unwrap());
        }

        last_card = Some(card.clone());
        if let Some(next) = card.prev_sibling()
            && let Ok(card_widget) = next.downcast::<Card>()
        {
            card = card_widget
        } else {
            return None;
        }
    }
}

/// Checks for a condition with the cards and returns the card index if the sequence ends with the given rank.
pub fn solver_check_up_to<R: Fn(&u8, &u8) -> bool>(
    stack: &Vec<u8>,
    rank: &str,
    rule: R,
) -> Option<usize> {
    if stack.is_empty() {
        return None;
    }
    let mut last_card = None;

    for i in (0..stack.len()).rev() {
        let card = stack[i];

        if let Some(ontop) = last_card
            && !rule(&card, &ontop)
        {
            return None;
        }

        if solver::card_rank(&card) == rank {
            return Some(i);
        }

        last_card = Some(card);
    }
    None
}

/// Creates a constant array from two numbers.
macro_rules! range_array {
    ($name:ident, $start:expr, $end:expr) => {
        const $name: [usize; $end - $start] = {
            let mut arr = [0; $end - $start];
            let mut i = 0;
            while i < ($end - $start) {
                arr[i] = $start + i;
                i += 1;
            }
            arr
        };
    };
}
pub(crate) use range_array;
