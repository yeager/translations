/* games.rs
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

use crate::{
    card::Card, card_stack::CardStack, card_stack::StackType, game_board::GameBoard, renderer,
    runtime, runtime::MoveInstruction, transfer_card_stack::TransferCardStack,
};
use adw::prelude::*;
use gettextrs::gettext;
use gtk::{gio, glib};
use std::sync::Mutex;

mod freecell;
mod klondike;
mod pyramid;
mod spider;
#[cfg(debug_assertions)]
mod test;
mod tri_peaks;
mod yukon;

#[allow(unused)]
pub const JOKERS: [&str; 2] = ["joker_red", "joker_black"];
pub const SUITES: [&str; 4] = ["club", "diamond", "heart", "spade"]; // Use this order because it is the AisleRiot card theme order
pub const RANKS: [&str; 13] = [
    "ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "jack", "queen", "king",
];

static CURRENT_GAME: Mutex<Option<Box<dyn Game>>> = Mutex::new(None);

pub fn load_game(game_id: &str, game_board: &GameBoard, seed: Option<u32>) {
    let window = crate::window::SolitaireWindow::get_window().unwrap();
    window
        .lookup_action("undo")
        .unwrap()
        .downcast::<gio::SimpleAction>()
        .unwrap()
        .set_enabled(false);
    window
        .lookup_action("redo")
        .unwrap()
        .downcast::<gio::SimpleAction>()
        .unwrap()
        .set_enabled(false);
    window.set_hint_drop_enabled(false);

    let theme_name = renderer::requested_theme();
    if theme_name != renderer::ACTIVE_THEME.with_borrow(|t| t.clone()) {
        let card_theme = renderer::theme_for_name(&theme_name);
        renderer::load_card_textures(RootExt::display(&window).monitors(), card_theme);
        renderer::ACTIVE_THEME.set(theme_name);
    }

    if let Some(seed) = seed {
        window.set_current_seed(seed);
    } else {
        let settings = gio::Settings::new(crate::APP_ID);
        if settings.boolean("use-seed") {
            window.set_current_seed(settings.uint("seed"));
        } else {
            window.set_current_seed(glib::real_time() as u32);
        }
    }

    // Store the current game type
    let mut game = CURRENT_GAME.lock().unwrap();
    match game_id {
        #[cfg(debug_assertions)]
        "test" => *game = Some(Box::new(test::Test::new_game(&game_board))),
        "klondike" => *game = Some(Box::new(klondike::Klondike::new_game(&game_board))),
        "freecell" => *game = Some(Box::new(freecell::FreeCell::new_game(&game_board))),
        "tri-peaks" => *game = Some(Box::new(tri_peaks::TriPeaks::new_game(&game_board))),
        "spider" => *game = Some(Box::new(spider::Spider::new_game(&game_board))),
        "pyramid" => *game = Some(Box::new(pyramid::Pyramid::new_game(&game_board))),
        "yukon" => *game = Some(Box::new(yukon::Yukon::new_game(&game_board))),
        _ => panic!("Unknown game: {}", game_id),
    }
}

pub fn unload(game_board: &GameBoard) {
    let mut game = CURRENT_GAME.lock().unwrap();
    *game = None;
    game_board.reset_positions();
    runtime::clear_history_and_moves();
    runtime::clear_state();
    runtime::update_redeals(0);
    let items = game_board.observe_children().n_items();
    for _ in 0..items {
        let child = game_board.first_child().expect("Couldn't get child");
        child.unparent();
        child.unrealize();
    }
    game_board.reset_layout();
    use gtk::subclass::prelude::*;
    game_board.imp().selected_card.replace(None);
}

pub fn game_loaded() -> bool {
    CURRENT_GAME.lock().unwrap().is_some()
}

pub fn games() -> Vec<&'static str> {
    vec![
        #[cfg(debug_assertions)]
        "test",
        "klondike",
        "freecell",
        "tri-peaks",
        "spider",
        "pyramid",
        "yukon",
    ]
}

pub fn try_game_name(game_id: &str) -> Option<String> {
    let name = match game_id {
        #[cfg(debug_assertions)]
        "test" => gettext("Test"),
        "klondike" => gettext("Klondike"),
        "freecell" => gettext("FreeCell"),
        "tri-peaks" => gettext("Tri-Peaks"),
        "spider" => gettext("Spider"),
        "pyramid" => gettext("Pyramid"),
        "yukon" => gettext("Yukon"),
        _ => {
            glib::g_warning!("solitaire", "Unknown game: {}", game_id);
            return None;
        }
    };
    Some(name)
}

pub fn game_name(game_id: &str) -> String {
    try_game_name(game_id).unwrap()
}

pub fn game_description(game_id: &str) -> String {
    match game_id {
        #[cfg(debug_assertions)]
        "test" => gettext("Test Game"),
        "klondike" => gettext("Classic Solitaire"),
        "freecell" => gettext("Build Foundations using Free Cells"),
        "tri-peaks" => gettext("Clear Three Peaks of Cards"),
        "spider" => gettext("Use eight foundations to clear the board"),
        "pyramid" => gettext("Match cards that add up to thirteen"),
        "yukon" => gettext("Klondike without stock or waste piles"),
        _ => "".to_string(),
    }
}

pub fn on_double_click(card: &Card, card_stack: &CardStack) {
    let mut game = CURRENT_GAME.lock().unwrap();
    if let Some(game) = game.as_mut() {
        game.card_double_click(card, card_stack);
    }
}

pub fn stack_click(stack: &CardStack) -> bool {
    let mut game = CURRENT_GAME.lock().unwrap();
    if let Some(game) = game.as_mut() {
        return game.stack_click(stack);
    }
    false
}

pub fn drag_completed(
    origin_stack: &CardStack,
    destination_stack: &CardStack,
    move_: &mut runtime::Move,
) {
    let mut game = CURRENT_GAME.lock().unwrap();
    if let Some(game) = game.as_mut() {
        game.drag_completed(origin_stack, destination_stack, move_);
    }
}

pub fn pre_undo_drag(
    origin_stack: &CardStack,
    dropped_stack: &CardStack,
    move_: &mut runtime::Move,
) {
    let mut game = CURRENT_GAME.lock().unwrap();
    if let Some(game) = game.as_mut() {
        game.pre_undo_drag(origin_stack, dropped_stack, move_);
    }
}

pub fn verify_drag(bottom_card: &Card, from_stack: &CardStack) -> bool {
    let mut game = CURRENT_GAME.lock().unwrap();
    if let Some(game) = game.as_mut() {
        game.verify_drag(bottom_card, from_stack)
    } else {
        false
    }
}

pub async fn verify_drag_async(bottom_card: &Card, from_stack: &CardStack) -> bool {
    let mut mutex = CURRENT_GAME.try_lock();
    while mutex.is_err() {
        glib::timeout_future(std::time::Duration::from_millis(10)).await;
        mutex = CURRENT_GAME.try_lock();
    }

    if let Some(game) = mutex.unwrap().as_mut() {
        game.verify_drag(bottom_card, from_stack)
    } else {
        false
    }
}

pub fn verify_drop(transfer_stack: &TransferCardStack, to_stack: &CardStack) -> bool {
    let mut game = CURRENT_GAME.lock().unwrap();
    if let Some(game) = game.as_mut() {
        game.verify_drop(transfer_stack, to_stack)
    } else {
        false
    }
}

#[allow(unused)]
pub async fn verify_drop_async(transfer_stack: &TransferCardStack, to_stack: &CardStack) -> bool {
    let mut mutex = CURRENT_GAME.try_lock();
    while mutex.is_err() {
        glib::timeout_future(std::time::Duration::from_millis(10)).await;
        mutex = CURRENT_GAME.try_lock();
    }

    if let Some(game) = mutex.unwrap().as_mut() {
        game.verify_drop(transfer_stack, to_stack)
    } else {
        false
    }
}

pub fn is_won_fn() -> Box<dyn FnMut(&mut solver::State) -> bool> {
    let mut game = CURRENT_GAME.lock().unwrap();
    game.as_mut().unwrap().is_won_fn()
}

fn get_gameboard() -> GameBoard {
    let window = crate::window::SolitaireWindow::get_window().unwrap();
    window.get_gameboard()
}

pub mod solver;

pub async fn try_game(game_id: &str, game_board: &GameBoard) -> Option<Vec<runtime::Move>> {
    solver::set_should_stop(false);
    for _ in 0..3 {
        if solver::should_stop() {
            return None;
        }
        load_game(game_id, &game_board, None);
        let stacks = game_board.observe_children();
        let mut game_state = Vec::new();
        for i in 0..stacks.n_items() {
            let stack = stacks.item(i).unwrap().downcast::<CardStack>().unwrap();
            game_state.push(stack.solver_stack());
        }
        #[cfg(feature = "solver-debug")]
        solver::solver_debug(
            &crate::window::SolitaireWindow::get_window().unwrap(),
            game_state.clone(),
        );

        let (sender, receiver) = async_channel::bounded(1);
        std::thread::spawn(move || {
            let mut game = CURRENT_GAME.lock().unwrap();
            if let Some(game) = game.as_mut() {
                let result = solver::solve(game_state, game.move_generator(), game.is_won_fn());
                sender.send_blocking(result).unwrap();
            }
        });
        while let Ok(result) = receiver.recv().await {
            if let Some(solver_history) = result {
                return Some(solver_history);
            }
        }
        unload(&game_board);
    }

    // Couldn't find a solution
    None
}

pub fn re_solve(game_state: Vec<Vec<u8>>) -> Option<Vec<runtime::Move>> {
    let (move_generator, is_won_fn);
    {
        let mut game = CURRENT_GAME.lock().unwrap();
        let game = game.as_mut().unwrap();
        move_generator = game.move_generator();
        is_won_fn = game.is_won_fn();
    }
    solver::set_should_stop(false);
    solver::solve(game_state, move_generator, is_won_fn)
}

pub mod common;

#[cfg(debug_assertions)]
pub fn test_solver_state() {
    use runtime::MoveInstruction::{Distribute, Flip, None};
    let mut game_state = Vec::new();
    let mut stack_a = Vec::new();
    stack_a.push(solver::card_id_to_solver(1, false));
    for i in 2..7 {
        stack_a.push(solver::card_id_to_solver(i, false));
    }
    for i in 7..9 {
        stack_a.push(solver::card_id_to_solver(i, true));
    }
    game_state.insert(0, stack_a);
    let stack_b = Vec::new();
    game_state.insert(1, stack_b);

    // SAMPLE MOVE UNDO CHECK
    let moves = vec![
        runtime::create_move(0, 6, 1, None),
        runtime::create_move(0, 0, 1, None),
        runtime::create_move(0, 6, 1, Flip),
        runtime::create_move(0, 0, 1, Flip),
        runtime::create_move(0, 1, 1, Distribute),
    ];

    for mut mv in moves {
        let mv_copy = mv.clone();
        let mut copy = game_state.clone();
        solver::perform_state_move(&mut mv, &mut copy, false);
        solver::perform_state_move(&mut mv, &mut copy, true);
        assert_eq!(game_state, copy, "move/undo mismatch for {:?}", mv);
        assert_eq!(mv, mv_copy, "move/undo mismatch for {:?}", mv);
    }

    assert_eq!(
        solver::card_id_to_solver(1, false),
        solver::card_flipped(&solver::card_id_to_solver(1, true))
    );

    let card_id = 5;
    let solver_card = solver::card_id_to_solver(card_id, false);
    assert_eq!(
        solver::card_flipped(&solver_card),
        solver::card_id_to_solver(card_id, true),
        "Card ID mismatch for {solver_card}"
    );
    assert_eq!(
        solver::is_one_rank_above(&solver::card_flipped(&card_id), &card_id),
        solver::is_one_rank_above(&card_id, &card_id),
        "Is one_rank_above mismatch for {solver_card}"
    );
}

trait Game: Send + Sync {
    fn new_game(game_board: &GameBoard) -> Self
    where
        Self: Sized;
    fn verify_drag(&self, bottom_card: &Card, from_stack: &CardStack) -> bool;
    fn verify_drop(&self, transfer_stack: &TransferCardStack, to_stack: &CardStack) -> bool;
    fn drag_completed(
        &self,
        origin_stack: &CardStack,
        destination_stack: &CardStack,
        move_: &mut runtime::Move,
    );
    fn pre_undo_drag(
        &self,
        prev_origin_stack: &CardStack,
        prev_destination_stack: &CardStack,
        move_: &mut runtime::Move,
    );
    fn card_double_click(&self, card: &Card, card_stack: &CardStack);
    fn stack_click(&self, card_stack: &CardStack) -> bool;
    fn move_generator(&self) -> Box<dyn FnMut(&mut solver::State)>;
    fn is_won_fn(&self) -> Box<dyn FnMut(&mut solver::State) -> bool>;
}
