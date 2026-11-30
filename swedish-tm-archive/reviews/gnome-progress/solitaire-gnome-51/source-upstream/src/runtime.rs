/* runtime.rs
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

use crate::{card::Card, card_stack::CardStack, games, window::SolitaireWindow};
use gtk::prelude::*;
use gtk::{gio, glib};

#[derive(Debug, Copy, Clone, PartialEq, serde::Serialize, serde::Deserialize)]
pub struct Move {
    pub origin_stack: usize,
    pub origin_index: usize,
    pub destination_stack: usize,
    pub destination_index: usize,
    pub instruction: MoveInstruction,
    pub flip_index: Option<usize>,
}

#[derive(Debug, Copy, Clone, PartialEq, serde::Serialize, serde::Deserialize)]
pub enum MoveInstruction {
    /// Flips the specified cards and flips their faces
    Flip,
    /// Flips the specified cards
    Turn,
    /// Gives one card to each stack, origin_index is the first stack, destination_stack is the last
    Distribute,
    None,
}

pub fn create_move(
    origin_stack: usize,
    origin_index: usize,
    destination_stack: usize,
    instruction: MoveInstruction,
) -> Move {
    Move {
        origin_stack,
        origin_index,
        destination_stack,
        destination_index: 0, // Whatever is preforming the move is responsible for setting this
        instruction,
        flip_index: None,
    }
}

/// The move must not have been performed yet.
pub fn create_move_from_widgets(
    origin_stack: &CardStack,
    card: &Card,
    destination_stack: &CardStack,
    instruction: MoveInstruction,
) -> Move {
    Move {
        origin_stack: origin_stack.index(),
        origin_index: origin_stack.card_pos(card).unwrap(),
        destination_stack: destination_stack.index(),
        destination_index: 0, // Whatever is preforming the move is responsible for setting this
        instruction,
        flip_index: None,
    }
}

use std::cell::{Cell, RefCell};
use std::time::Duration;

thread_local! {
    static STACKS: RefCell<Vec<CardStack>> = RefCell::new(Vec::new());
    static SOLUTION_MOVES: RefCell<Vec<Move>> = RefCell::new(Vec::new());
    static HISTORY: RefCell<Vec<Move>> = RefCell::new(Vec::new());
    static UNDO_HISTORY: RefCell<Vec<Move>> = RefCell::new(Vec::new());
    static N_REDEALS: Cell<u8> = Cell::new(0);
    static IS_WON_FN: RefCell<Option<Box<dyn FnMut(&mut games::solver::State) -> bool>>> = RefCell::new(None);
    pub static USE_SOLVER: Cell<bool> = Cell::new(false);
    pub static TIME_SCORES: Cell<bool> = Cell::new(false);
    // Re-solve multithreading
    static LATEST_SOLVING: Cell<usize> = Cell::new(0);
    static FIRST_UNSOLVABLE: Cell<usize> = Cell::new(usize::MAX);
    static FIRST_UNSOLVABLE_HISTORY: RefCell<Vec<Move>> = RefCell::new(Vec::new());
    static NOTIFY_UNSOLVABLE: Cell<bool> = Cell::new(true);
    static SOLVER_THREADS: RefCell<Vec<std::thread::JoinHandle<()>>> = RefCell::new(Vec::new());
}

pub fn perform_move(move_: &mut Move) {
    let origin_stack = get_stack(move_.origin_stack).unwrap();
    let destination_stack = get_stack(move_.destination_stack).unwrap();
    perform_move_with_stacks(move_, &origin_stack, &destination_stack);
}

fn perform_normal_move(origin: &CardStack, destination: &CardStack, origin_index: usize) {
    let transfer_stack = origin.split_to_new_on(origin_index);
    destination.merge_stack(&transfer_stack);
}

fn perform_flip_move(origin: &CardStack, destination: &CardStack, origin_index: usize) {
    for _ in origin_index..origin.n_cards() {
        let card = origin.last_card().unwrap();
        card.flip();
        origin.remove_card(&card);
        destination.add_card(&card);
    }
}

fn perform_turn_move(origin: &CardStack, destination: &CardStack, origin_index: usize) {
    for _ in origin_index..origin.n_cards() {
        let card = origin.last_card().unwrap();
        origin.remove_card(&card);
        destination.add_card(&card);
    }
}

fn perform_distribute_move(move_: &Move, origin: &CardStack, undo: bool) {
    fn move_card(origin: &CardStack, destination: &CardStack, flip: bool) {
        let card = origin.last_card().unwrap();
        origin.remove_card(&card);
        if flip {
            card.flip();
        }
        destination.add_card(&card);
    }

    let flip = move_.flip_index.is_some();
    if undo {
        for i in (move_.origin_index..(move_.destination_stack + 1)).rev() {
            let destination = get_stack(i).unwrap();
            move_card(&destination, origin, flip);
        }
    } else {
        for i in move_.origin_index..(move_.destination_stack + 1) {
            let destination = get_stack(i).unwrap();
            move_card(origin, &destination, flip);
        }
    }
}

pub fn perform_move_with_stacks(move_: &mut Move, origin: &CardStack, destination: &CardStack) {
    move_.destination_index = destination.n_cards();
    match move_.instruction {
        MoveInstruction::Flip => perform_flip_move(origin, destination, move_.origin_index),
        MoveInstruction::Turn => perform_turn_move(origin, destination, move_.origin_index),
        MoveInstruction::Distribute => perform_distribute_move(move_, origin, false),
        MoveInstruction::None => perform_normal_move(origin, destination, move_.origin_index),
    }
}

pub fn perform_move_with_stacks_undo(
    move_: &mut Move,
    origin: &CardStack,
    destination: &CardStack,
) {
    match move_.instruction {
        MoveInstruction::Flip => perform_flip_move(destination, origin, move_.destination_index),
        MoveInstruction::Turn => perform_turn_move(destination, origin, move_.destination_index),
        MoveInstruction::Distribute => perform_distribute_move(move_, origin, true),
        MoveInstruction::None => perform_normal_move(destination, origin, move_.destination_index),
    }
}

pub fn add_to_history(move_: Move) {
    if move_.origin_stack == move_.destination_stack {
        return;
    }
    let window = SolitaireWindow::get_window().unwrap();
    // Remove invalidated undo entries
    UNDO_HISTORY.with_borrow_mut(|undos| undos.clear());
    HISTORY.with_borrow_mut(|h| h.push(move_.clone()));
    update_redo_actions(&window);
    if !TIME_SCORES.get() {
        window.set_moves(HISTORY.with_borrow(|x| x.len()));
    }
    window.unhighlight_card();
    let game_state = get_solver_state();
    let mut partial_solver_state = games::solver::new_partial_state(game_state.to_owned());
    if IS_WON_FN.with_borrow_mut(|f| f.as_mut().unwrap()(&mut partial_solver_state)) {
        window.set_hint_drop_enabled(false);
        window.won_dialog();
        return;
    }
    if let Some(solution_move) = current_hint()
        && solution_move == move_
    {
        SOLUTION_MOVES.with_borrow_mut(|s| s.remove(0));
        return;
    }
    if USE_SOLVER.get() {
        re_solve_threaded(&window, game_state);
    }
}

pub fn undo_last_move(window: &SolitaireWindow) {
    if HISTORY.with_borrow(|h| h.is_empty()) {
        return;
    }
    HISTORY.with_borrow_mut(|history| {
        let mut last_entry = history.pop().unwrap();
        let origin_stack = get_stack(last_entry.origin_stack).unwrap();
        let destination_stack = get_stack(last_entry.destination_stack).unwrap();
        games::pre_undo_drag(&origin_stack, &destination_stack, &mut last_entry);
        perform_move_with_stacks_undo(&mut last_entry, &origin_stack, &destination_stack);
        if SOLUTION_MOVES.with_borrow(|s| !s.is_empty()) {
            // Fixme: This will make won games be re-solved
            SOLUTION_MOVES.with_borrow_mut(|s| s.insert(0, last_entry.clone()));
        }
        UNDO_HISTORY.with_borrow_mut(|undos| undos.push(last_entry));
    });
    if !TIME_SCORES.get() {
        window.set_moves(HISTORY.with_borrow(|x| x.len()));
    }
}

fn undo_many(last_index: usize, window: &SolitaireWindow) {
    if HISTORY.with_borrow(|h| h.is_empty()) {
        return;
    }
    HISTORY.with_borrow_mut(|history| {
        for _ in last_index..history.len() {
            let mut last_entry = history.pop().unwrap();
            let origin_stack = get_stack(last_entry.origin_stack).unwrap();
            let destination_stack = get_stack(last_entry.destination_stack).unwrap();
            games::pre_undo_drag(&origin_stack, &destination_stack, &mut last_entry);
            perform_move_with_stacks_undo(&mut last_entry, &origin_stack, &destination_stack);
            UNDO_HISTORY.with_borrow_mut(|undos| undos.push(last_entry));
        }
    });
    if !TIME_SCORES.get() {
        window.set_moves(HISTORY.with_borrow(|x| x.len()));
    }
}

pub fn redo_first_move(window: &SolitaireWindow) {
    if UNDO_HISTORY.with_borrow(|undos| undos.is_empty()) {
        return;
    }
    UNDO_HISTORY.with_borrow_mut(|undos| {
        let mut first_entry = undos.pop().unwrap();
        let origin_stack = get_stack(first_entry.origin_stack).unwrap();
        let destination_stack = get_stack(first_entry.destination_stack).unwrap();
        perform_move(&mut first_entry);
        games::drag_completed(&origin_stack, &destination_stack, &mut first_entry);
        HISTORY.with_borrow_mut(|history| history.push(first_entry.clone()));

        if !USE_SOLVER.get() {
            return;
        }
        if let Some(solution_move) = current_hint()
            && solution_move == first_entry
        {
            SOLUTION_MOVES.with_borrow_mut(|s| s.remove(0));
            return;
        }
        let game_state = get_solver_state();
        re_solve_threaded(&SolitaireWindow::get_window().unwrap(), game_state);
    });
    if !TIME_SCORES.get() {
        window.set_moves(HISTORY.with_borrow(|x| x.len()));
    }
}

pub fn update_redo_actions(window: &SolitaireWindow) {
    let undo_action = window
        .lookup_action("undo")
        .unwrap()
        .downcast::<gio::SimpleAction>()
        .unwrap();
    let redo_action = window
        .lookup_action("redo")
        .unwrap()
        .downcast::<gio::SimpleAction>()
        .unwrap();
    HISTORY.with_borrow(|h| undo_action.set_enabled(!h.is_empty()));
    UNDO_HISTORY.with_borrow(|undos| redo_action.set_enabled(!undos.is_empty()));
}

pub fn clear_history_and_moves() {
    HISTORY.with_borrow_mut(|h| h.clear());
    UNDO_HISTORY.with_borrow_mut(|undos| undos.clear());
    SOLUTION_MOVES.with_borrow_mut(|s| s.clear());
    FIRST_UNSOLVABLE.set(usize::MAX);
    FIRST_UNSOLVABLE_HISTORY.set(Vec::new());
}

pub fn get_stack(pos: usize) -> Option<CardStack> {
    STACKS.with_borrow(|stacks| stacks.get(pos).cloned())
}

pub fn add_stack(stack: &CardStack) -> usize {
    STACKS.with_borrow_mut(|stacks| stacks.push(stack.clone()));
    STACKS.with_borrow(|stacks| stacks.len() - 1)
}

pub fn clear_state() {
    STACKS.with_borrow_mut(|stacks| stacks.clear());
}

pub fn get_solver_state() -> Vec<Vec<u8>> {
    STACKS.with_borrow(|stacks| {
        let mut solver_stacks = Vec::new();
        for stack in stacks.iter() {
            solver_stacks.push(stack.solver_stack())
        }
        solver_stacks
    })
}

pub fn set_won_fn<F: FnMut(&mut games::solver::State) -> bool + 'static>(f: F) {
    IS_WON_FN.set(Some(Box::new(f)));
}

pub fn n_redeals() -> u8 {
    N_REDEALS.get()
}

pub fn update_redeals(n: u8) {
    N_REDEALS.set(n);
}

pub fn current_hint() -> Option<Move> {
    SOLUTION_MOVES.with_borrow(|moves| moves.first().cloned())
}

pub fn set_solution(moves: Vec<Move>) {
    SOLUTION_MOVES.set(moves);
    NOTIFY_UNSOLVABLE.set(true);
}

pub fn history_len() -> usize {
    HISTORY.with_borrow(|x| x.len())
}

pub fn save_history() -> (Vec<Move>, Vec<Move>) {
    (
        HISTORY.with_borrow(|h| h.clone()),
        UNDO_HISTORY.with_borrow(|undos| undos.clone()),
    )
}

pub fn restore_history(window: &SolitaireWindow, mut history: Vec<Move>, undo_history: Vec<Move>) {
    let use_solver = USE_SOLVER.get();
    USE_SOLVER.set(false); // Don't let moves created by the game start a solver

    for move_ in &mut history {
        if HISTORY.with_borrow(|h| h.contains(move_)) {
            // Make sure we aren't repeating moves created by the game
            continue;
        }
        perform_move(move_);
        games::drag_completed(
            &get_stack(move_.origin_stack).unwrap(),
            &get_stack(move_.destination_stack).unwrap(),
            move_,
        );
    }
    HISTORY.set(history);
    UNDO_HISTORY.set(undo_history);
    update_redo_actions(&window);

    USE_SOLVER.set(use_solver);
    let game_state = get_solver_state();
    if USE_SOLVER.get() {
        re_solve_threaded(&window, game_state);
    }
}

pub fn drop() {
    let solution = SOLUTION_MOVES.with_borrow(|s| s.clone());
    glib::spawn_future_local(async move {
        for mut move_ in solution {
            let origin_stack = get_stack(move_.origin_stack).unwrap();
            let destination_stack = get_stack(move_.destination_stack).unwrap();
            perform_move_with_stacks(&mut move_, &origin_stack, &destination_stack);
            games::drag_completed(&origin_stack, &destination_stack, &mut move_);
            add_to_history(move_);
            glib::timeout_future(Duration::from_millis(300)).await;
        }
    });
}

pub fn set_can_drop(can_drop: bool) {
    SolitaireWindow::get_window()
        .unwrap()
        .set_can_drop(can_drop);
}

fn re_solve_threaded(window: &SolitaireWindow, game_state: Vec<Vec<u8>>) {
    fn clear_and_abort_threads() {
        games::solver::set_should_stop(true);
        SOLVER_THREADS.with_borrow_mut(|t| t.clear());
    }

    window.set_hint_drop_enabled(false);
    glib::spawn_future_local(glib::clone!(
        #[weak]
        window,
        async move {
            let discarded_solver_history = SOLUTION_MOVES.with_borrow(|s| s.clone());
            let move_index = HISTORY.with_borrow(|h| h.len());
            let (sender, receiver) = async_channel::bounded(1);
            let t = std::thread::spawn(move || {
                let result = games::re_solve(game_state);
                sender.send_blocking(result).unwrap();
            });
            SOLVER_THREADS.with_borrow_mut(|s| s.push(t));
            while let Ok(result) = receiver.recv().await {
                if let Some(history) = result {
                    if move_index < HISTORY.with_borrow(|h| h.len()) {
                        continue;
                    }
                    clear_and_abort_threads();
                    if history.is_empty() {
                        continue;
                    }
                    set_solution(history);
                    if SOLUTION_MOVES.with_borrow(|s| s.is_empty()) {
                        if move_index < FIRST_UNSOLVABLE.get() {
                            FIRST_UNSOLVABLE.set(move_index);
                            FIRST_UNSOLVABLE_HISTORY.set(discarded_solver_history.clone());
                        }
                        continue;
                    }
                    FIRST_UNSOLVABLE.set(usize::MAX);
                    window.set_hint_drop_enabled(true);
                } else {
                    if move_index < FIRST_UNSOLVABLE.get() && !games::solver::should_stop() {
                        FIRST_UNSOLVABLE.set(move_index);
                        FIRST_UNSOLVABLE_HISTORY.set(discarded_solver_history.clone());
                    }
                    let first_unsolvable = FIRST_UNSOLVABLE.get();
                    if move_index == HISTORY.with_borrow(|h| h.len()) {
                        clear_and_abort_threads();
                        SOLUTION_MOVES.set(Vec::new());
                        if NOTIFY_UNSOLVABLE.get()
                            && gio::Settings::new(crate::APP_ID).boolean("unwinnable-warning")
                        {
                            window.incompatible_move_dialog(
                                glib::clone!(
                                    #[weak]
                                    window,
                                    move |_dialog, _response| {
                                        // Undo Button
                                        undo_many(first_unsolvable - 1, &window);
                                        update_redo_actions(&window);
                                        let first_unsolvable_h = FIRST_UNSOLVABLE_HISTORY.take();
                                        window
                                            .set_hint_drop_enabled(!first_unsolvable_h.is_empty());
                                        SOLUTION_MOVES.set(first_unsolvable_h);
                                    }
                                ),
                                move |_dialog, _response| {
                                    // Keep Playing button
                                    NOTIFY_UNSOLVABLE.set(false);
                                },
                            );
                        }
                        FIRST_UNSOLVABLE.set(usize::MAX);
                    }
                }
            }
        }
    ));
}
