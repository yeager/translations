/* window.rs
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
    card::Card, card_stack::CardStack, game_board::GameBoard, game_row::GameRow, games, runtime,
};
use adw::{prelude::*, subclass::prelude::*};
use gettextrs::gettext;
use gtk::{gio, glib};
use lggs::prelude::*;
use std::cell::{Cell, RefCell};

#[derive(Clone, serde::Serialize, serde::Deserialize)]
struct GameSave {
    game_id: String,
    seed: u32,
    time: f64, // -1f64 if no time was kept
    history: Vec<runtime::Move>,
    undo_history: Vec<runtime::Move>,
    redeals: u8,
}

#[derive(Clone, serde::Deserialize)]
struct OldGameSave {
    game_id: String,
    seed: u32,
    time: f64, // -1f64 if no time was kept
    history: Vec<runtime::Move>,
    undo_history: Vec<runtime::Move>,
}

thread_local! {
    static SELF: RefCell<Option<SolitaireWindow>> = RefCell::new(None);
}

mod imp {
    use super::*;

    #[derive(Default, gtk::CompositeTemplate, glib::Properties)]
    #[properties(wrapper_type = super::SolitaireWindow)]
    #[template(resource = "/org/gnome/gitlab/wwarner/Solitaire/window.ui")]
    pub struct SolitaireWindow {
        // Template widgets
        #[template_child]
        pub nav_view: TemplateChild<adw::NavigationView>,
        #[template_child]
        pub list: TemplateChild<gtk::ListBox>,
        #[template_child]
        pub unfinished_group: TemplateChild<adw::PreferencesGroup>,
        #[template_child]
        pub unfinished_clamp: TemplateChild<adw::Clamp>,
        #[template_child]
        pub unfinished_list: TemplateChild<gtk::ListBox>,
        #[template_child]
        pub nav_page: TemplateChild<adw::NavigationPage>,
        #[template_child]
        pub game_title: TemplateChild<adw::WindowTitle>,
        #[template_child]
        pub game_stack: TemplateChild<gtk::Stack>,
        #[template_child]
        pub game_bin: TemplateChild<adw::Bin>,
        #[template_child]
        pub toast_overlay: TemplateChild<adw::ToastOverlay>,
        #[template_child]
        pub search_bar: TemplateChild<gtk::SearchBar>,
        #[template_child]
        pub search_entry: TemplateChild<gtk::SearchEntry>,
        #[template_child]
        pub search_stack: TemplateChild<gtk::Stack>,
        #[template_child]
        pub search_page: TemplateChild<gtk::ScrolledWindow>,
        #[template_child]
        pub empty_page: TemplateChild<adw::StatusPage>,
        #[template_child]
        pub hint_or_drop: TemplateChild<gtk::Button>,
        #[template_child]
        pub welcome: TemplateChild<adw::StatusPage>,
        #[template_child]
        pub welcome_revealer: TemplateChild<gtk::Revealer>,

        pub can_drop: Cell<bool>,
        pub new_game_is_safe: Cell<bool>,
        pub good_search: Cell<bool>,
        // Keep the row being deleted in memory
        pub deleting_row: RefCell<Option<GameRow>>,

        pub start_time: Cell<Option<std::time::Instant>>,
        pub elapsed_time: Cell<std::time::Duration>,
        pub update_clock: Cell<bool>,
        pub block_scoring: Cell<bool>,
        pub moves: Cell<usize>,
        pub current_seed: Cell<u32>,

        pub recent_game_id: Cell<Option<String>>,
        #[property(get, set)]
        pub scores: RefCell<Option<lggs::ScoresContext>>,
        pub highlighted_card: RefCell<Option<Card>>,
    }

    #[glib::object_subclass]
    impl ObjectSubclass for SolitaireWindow {
        const NAME: &'static str = "SolitaireWindow";
        type Type = super::SolitaireWindow;
        type ParentType = adw::ApplicationWindow;

        fn class_init(klass: &mut Self::Class) {
            klass.bind_template();
            klass.bind_template_instance_callbacks();
        }

        fn instance_init(obj: &glib::subclass::InitializingObject<Self>) {
            obj.init_template();
        }
    }

    #[glib::derived_properties]
    impl ObjectImpl for SolitaireWindow {
        fn constructed(&self) {
            self.parent_constructed();
            let obj = self.obj();
            obj.setup_gactions();

            let settings = gio::Settings::new(crate::config::APP_ID);
            let time_scores = settings.string("score-method") == "time";
            runtime::TIME_SCORES.set(time_scores);

            obj.populate_game_list(&obj.imp().list.get());
            let welcome_revealer = self.welcome_revealer.get();
            self.search_bar
                .get()
                .connect_search_mode_enabled_notify(move |search_bar| {
                    welcome_revealer.set_reveal_child(!search_bar.is_search_mode())
                });
            self.welcome
                .get()
                .set_icon_name(Some(crate::config::APP_ID));
            SELF.set(Some(obj.clone()));
            self.game_bin.get().set_child(Some(&GameBoard::new()));

            if runtime::TIME_SCORES.get() {
                obj.connect_is_active_notify(|this| {
                    if this.imp().block_scoring.get() {
                        return;
                    }
                    if this.is_active() {
                        if this.imp().start_time.get().is_some() {
                            return; // The clock is already running
                        }
                        this.imp().start_time.set(Some(std::time::Instant::now()));
                        this.imp().update_clock.set(true);
                        this.clock_tick();
                    } else {
                        this.stop_clock();
                    }
                });
            }

            let moves_string = gettext("Moves");
            obj.set_scores(lggs::ScoresContext::new(
                &settings.string("score-method"),
                &gettext("Game"),
                super::SolitaireWindow::category_for_id,
                if time_scores {
                    lggs::ScoresStyle::TimeLessIsBetter
                } else {
                    lggs::ScoresStyle::PointsLessIsBetter
                },
                Some(crate::config::APP_ID),
                -1,
                if !time_scores {
                    Some(&moves_string)
                } else {
                    None
                },
            ));

            obj.set_default_size(settings.int("window-width"), settings.int("window-height"));
            obj.set_maximized(settings.boolean("maximized"));

            adw::StyleManager::default().connect_dark_notify(glib::clone!(
                #[weak]
                obj,
                move |manager| {
                    let is_dark = manager.is_dark();
                    let settings = gio::Settings::new(crate::APP_ID);
                    let theme_name = settings.string("theme").to_string();

                    if theme_name == "minimum" && is_dark {
                        obj.change_theme("minimum_dark");
                    }

                    if theme_name == "minimum_dark" && !is_dark {
                        obj.change_theme("minimum");
                    }
                }
            ));
        }
    }
    impl WidgetImpl for SolitaireWindow {
        fn unrealize(&self) {
            self.obj().save_game().unwrap_or_else(|e| {
                glib::g_warning!("solitaire", "Failed to save unfinished game on close: {e}")
            });
            self.parent_unrealize();
        }
    }
    impl WindowImpl for SolitaireWindow {
        fn close_request(&self) -> glib::Propagation {
            self.obj().save_size().unwrap_or_else(|e| {
                glib::g_warning!("solitaire", "Failed to save window size on close: {e}")
            });
            glib::Propagation::Proceed
        }
    }
    impl ApplicationWindowImpl for SolitaireWindow {}
    impl AdwApplicationWindowImpl for SolitaireWindow {}
}

glib::wrapper! {
    pub struct SolitaireWindow(ObjectSubclass<imp::SolitaireWindow>)
        @extends gtk::Widget, gtk::Window, gtk::ApplicationWindow, adw::ApplicationWindow,
        @implements gio::ActionMap, gio::ActionGroup,
                    gtk::Root, gtk::Native, gtk::ShortcutManager,
                    gtk::Accessible, gtk::Buildable, gtk::ConstraintTarget;
}

#[gtk::template_callbacks]
impl SolitaireWindow {
    pub fn new<P: IsA<gtk::Application>>(application: &P) -> Self {
        glib::Object::builder()
            .property("application", application)
            .build()
    }

    #[inline]
    pub fn get_gameboard(&self) -> GameBoard {
        self.imp()
            .game_bin
            .get()
            .child()
            .unwrap()
            .downcast()
            .unwrap()
    }

    fn drop(&self) {
        runtime::drop();
    }

    fn hint(&self) {
        if let Some(move_) = runtime::current_hint()
            && let Some(source_stack) = runtime::get_stack(move_.origin_stack)
        {
            let source_stack = source_stack.downcast::<CardStack>().unwrap();
            let card = source_stack.get_card(move_.origin_index).unwrap();
            card.add_css_class("highlight");
            self.imp().highlighted_card.replace(Some(card));
        }
    }

    pub fn unhighlight_card(&self) {
        if let Some(card) = self.imp().highlighted_card.take() {
            card.remove_css_class("highlight");
        }
    }

    fn undo(&self) {
        runtime::undo_last_move(&self);
        runtime::update_redo_actions(self);
    }

    fn redo(&self) {
        runtime::redo_first_move(&self);
        runtime::update_redo_actions(self);
    }

    fn setup_gactions(&self) {
        let drop_action = gio::ActionEntry::builder("drop")
            .activate(move |win: &Self, _, _| win.drop())
            .build();
        let hint_action = gio::ActionEntry::builder("hint")
            .activate(move |win: &Self, _, _| win.hint())
            .build();
        let undo_action = gio::ActionEntry::builder("undo")
            .activate(move |win: &Self, _, _| win.undo())
            .build();
        let redo_action = gio::ActionEntry::builder("redo")
            .activate(move |win: &Self, _, _| win.redo())
            .build();
        let scores_action = gio::ActionEntry::builder("scores")
            .activate(move |win: &Self, _, _| win.show_scores())
            .build();
        self.add_action_entries([
            drop_action,
            hint_action,
            undo_action,
            redo_action,
            scores_action,
        ]);
    }

    fn window_setup(game: &str) -> (SolitaireWindow, GameBoard) {
        let window = SolitaireWindow::get_window().unwrap();
        window.imp().can_drop.set(true); // Don't let set_can_drop exit early
        window.set_can_drop(false);
        window.imp().new_game_is_safe.set(false);
        let nav = window.imp().nav_view.get();
        if nav.visible_page_tag().unwrap() != "game" {
            nav.push_by_tag("game");
        }
        window.imp().game_stack.set_visible_child_name("spinner");
        let game_board = window.get_gameboard();
        #[cfg(debug_assertions)]
        games::test_solver_state();

        window.imp().game_title.set_title(&games::game_name(game));
        window.imp().game_title.set_subtitle("");
        window.imp().recent_game_id.set(Some(game.to_string()));
        (window, game_board)
    }

    fn start_game(game_id: &str) {
        let game = game_id.to_owned();
        let (window, game_board) = Self::window_setup(&game);

        // Run the solver async blocking the UI
        glib::spawn_future_local(glib::clone!(
            #[weak]
            window,
            async move {
                let use_solver = gio::Settings::new(crate::APP_ID).get::<bool>("solver");
                runtime::USE_SOLVER.set(use_solver);
                if !use_solver {
                    games::load_game(&game, &game_board, None);
                    window.imp().game_stack.set_visible_child_name("grid");
                    let won_fn = games::is_won_fn();
                    runtime::set_won_fn(won_fn);
                    window.setup_time_or_moves(0f64);
                    return;
                }

                if let Some(solution) = games::try_game(&game, &game_board).await {
                    window.imp().game_stack.set_visible_child_name("grid");
                    if !solution.is_empty() {
                        window.set_hint_drop_enabled(true);
                    }
                    runtime::set_solution(solution);
                    let won_fn = games::is_won_fn();
                    runtime::set_won_fn(won_fn);
                    window.setup_time_or_moves(0f64);
                } else {
                    if games::solver::should_stop() {
                        return;
                    }
                    let dialog = adw::AlertDialog::builder()
                        .heading(gettext("Failed to make a winnable game"))
                        .body(gettext("Would you like to try again?"))
                        .default_response("accept")
                        .close_response("delete_event")
                        .build();
                    dialog.add_responses(&[
                        ("delete_event", gettext("Go Back").as_str()),
                        ("accept", gettext("Try Again").as_str()),
                    ]);
                    dialog.set_response_appearance("accept", adw::ResponseAppearance::Suggested);
                    dialog.connect_response(Some("accept"), move |_dialog, _response| {
                        Self::start_game(&game);
                    });

                    dialog.connect_response(Some("delete_event"), move |dialog, _response| {
                        dialog
                            .root()
                            .unwrap()
                            .downcast::<SolitaireWindow>()
                            .unwrap()
                            .imp()
                            .nav_view
                            .pop_to_tag("chooser");
                    });

                    dialog.present(Some(&window));
                }
            }
        ));
    }

    fn add_unfinished(&self, save: GameSave, path: std::path::PathBuf) {
        if !games::games().contains(&save.game_id.as_str()) {
            return;
        }

        if (save.time == -1f64) == runtime::TIME_SCORES.get() {
            return;
        }

        let unfinished_list = self.imp().unfinished_list.get();

        if let None = unfinished_list.first_child() {
            self.imp().unfinished_clamp.get().set_visible(true);
        }

        use glib::closure_local;

        let game_row = GameRow::new_unfinished(&save.game_id, path);
        unfinished_list.prepend(&game_row);

        game_row.connect_activated(move |game_row| {
            let path = game_row.imp().save_path.borrow().clone().unwrap();

            std::fs::remove_file(&path).unwrap_or_else(|e| {
                glib::g_warning!("solitaire", "Failed to remove game save: {e}");
            });
            unfinished_list.remove(game_row);
            let save = save.clone();

            // Run the solver async blocking the UI
            glib::spawn_future_local(async move {
                let (window, game_board) = Self::window_setup(&save.game_id);

                if let None = window.imp().unfinished_list.first_child() {
                    window.imp().unfinished_clamp.get().set_visible(false);
                }

                let use_solver = gio::Settings::new(crate::APP_ID).get::<bool>("solver");
                runtime::USE_SOLVER.set(use_solver);

                games::load_game(&save.game_id, &game_board, Some(save.seed));
                let won_fn = games::is_won_fn();
                runtime::set_won_fn(won_fn);

                let history_len = save.history.len();
                runtime::restore_history(&window, save.history, save.undo_history);
                runtime::update_redeals(save.redeals);

                window.imp().game_stack.set_visible_child_name("grid");

                window.setup_time_or_moves(save.time);
                if !runtime::TIME_SCORES.get() {
                    window.set_moves(history_len);
                }
            });
        });

        game_row.connect_closure(
            "start-delete",
            false,
            closure_local!(move |game_row: GameRow| {
                let window = Self::get_window().unwrap();

                window.imp().unfinished_list.get().remove(&game_row);
                window.imp().deleting_row.replace(Some(game_row));

                if let None = window.imp().unfinished_list.first_child() {
                    window.imp().unfinished_clamp.get().set_visible(false);
                }
            }),
        );

        game_row.connect_closure(
            "finish-delete",
            false,
            closure_local!(move |_game_row: GameRow, path: std::path::PathBuf| {
                Self::get_window().unwrap().imp().deleting_row.replace(None);

                std::fs::remove_file(&path).unwrap_or_else(|e| {
                    glib::g_warning!("solitaire", "Failed to remove game save: {e}");
                });
            }),
        );

        game_row.connect_closure(
            "undo-delete",
            false,
            closure_local!(move |game_row: GameRow| {
                let window = Self::get_window().unwrap();

                window.imp().unfinished_list.get().prepend(&game_row);
                window.imp().unfinished_clamp.get().set_visible(true);
                window.imp().deleting_row.replace(None);
            }),
        );
    }

    fn populate_game_list(&self, list: &gtk::ListBox) {
        for game_id in games::games() {
            let game_row = GameRow::new(&game_id);
            game_row.connect_activated(move |_| Self::start_game(game_id));
            list.append(&game_row);
        }

        for (save, path) in Self::read_saves() {
            self.add_unfinished(save, path);
        }

        let search_entry = self.imp().search_entry.get();
        list.set_filter_func(glib::clone!(
            #[weak(rename_to=this)]
            self,
            #[weak]
            search_entry,
            #[upgrade_or]
            true,
            move |row| {
                let row = row.clone().downcast::<adw::ActionRow>().unwrap();
                let row_text = row.title().to_uppercase();
                let matches = row_text.contains(&search_entry.text().to_uppercase());
                if matches {
                    this.imp().good_search.set(true)
                }
                matches
            }
        ));
        let search_stack = self.imp().search_stack.get();
        let search_page = self.imp().search_page.get();
        let empty_page = self.imp().empty_page.get();
        search_entry.connect_search_changed(glib::clone!(
            #[weak(rename_to=this)]
            self,
            #[weak]
            list,
            move |_| {
                this.imp().good_search.set(false);
                list.invalidate_filter();
                if this.imp().good_search.get() {
                    search_stack.set_visible_child(&search_page);
                } else {
                    search_stack.set_visible_child(&empty_page);
                }
            }
        ));
    }

    fn cancel_game(game_board: &GameBoard, nav_view: &adw::NavigationView) {
        games::unload(&game_board);
        games::solver::set_should_stop(true);
        nav_view.pop_to_tag("chooser");
    }

    #[template_callback]
    fn new_game_clicked(&self, _button: &gtk::Button) {
        let nav_view = self.imp().nav_view.get();
        let game_board = self.get_gameboard();
        if self.imp().new_game_is_safe.get() || runtime::history_len() == 0 {
            Self::cancel_game(&game_board, &nav_view);
            return;
        }

        let save = self.compile_save();
        match self.write_save(&save) {
            Ok(path) => self.add_unfinished(save, path),
            Err(e) => glib::g_warning!(
                "solitaire",
                "Failed to save unfinished game on navigation: {e}"
            ),
        }

        nav_view.pop_to_tag("chooser");

        Self::cancel_game(&game_board, &nav_view);
    }

    #[template_callback]
    fn new_deal_clicked(&self, _button: &gtk::Button) {
        games::unload(&self.get_gameboard());
        games::solver::set_should_stop(true);
        let game_id = self.imp().recent_game_id.take().unwrap();
        self.imp().recent_game_id.set(Some(game_id.clone()));
        Self::start_game(&game_id);
    }

    pub fn get_window() -> Option<SolitaireWindow> {
        SELF.with(|window| window.borrow().to_owned())
    }

    pub fn incompatible_move_dialog<
        U: Fn(&adw::AlertDialog, &str) + 'static,
        K: Fn(&adw::AlertDialog, &str) + 'static,
    >(
        &self,
        undo_move: U,
        keep_playing: K,
    ) {
        let dialog = adw::AlertDialog::builder()
            .heading(gettext("Game is no longer winnable"))
            .body(gettext("A recent move has made the game impossible to win"))
            .default_response("undo")
            .close_response("delete_event")
            .build();
        dialog.add_responses(&[
            ("delete_event", &*gettext("Keep Playing")),
            ("new_game", &*gettext("New Game")),
            ("undo", &*gettext("Undo Move")),
        ]);
        dialog.set_response_appearance("undo", adw::ResponseAppearance::Suggested);
        dialog.set_response_appearance("delete_event", adw::ResponseAppearance::Destructive);
        dialog.connect_response(Some("undo"), undo_move);
        dialog.connect_response(
            Some("new_game"),
            glib::clone!(
                #[weak(rename_to=this)]
                self,
                move |_, _| Self::cancel_game(&this.get_gameboard(), &this.imp().nav_view.get())
            ),
        );
        dialog.connect_response(Some("delete_event"), keep_playing);
        dialog.present(Some(self));
    }

    fn score_dialog_result(&self, result: Result<lggs::ScoresAddScoreResult, glib::Error>) {
        use lggs::ScoresAddScoreAction::*;
        match result {
            Err(e) => {
                glib::g_warning!("solitaire", "Failed to add score: {}", e);
                return;
            }
            Ok(result) => match result.action {
                NewGame => {
                    Self::cancel_game(&self.get_gameboard(), &self.imp().nav_view.get());
                }
                Quit => {
                    self.application().unwrap().quit();
                }
                _ => {}
            },
        }
    }

    pub fn won_dialog(&self) {
        if self.imp().block_scoring.get() {
            return;
        }
        self.imp().new_game_is_safe.set(true);
        self.imp().block_scoring.set(true);
        let value;
        if runtime::TIME_SCORES.get() {
            self.stop_clock();
            value = self.imp().elapsed_time.get().as_secs() as i64;
        } else {
            value = self.imp().moves.get() as i64;
        }
        self.scores().unwrap().add_score_full(
            value,
            &self.current_category().unwrap(),
            None,
            Some(self),
            true,
            None::<&gio::Cancellable>,
            glib::clone!(
                #[weak(rename_to=this)]
                self,
                move |result| this.score_dialog_result(result)
            ),
        );
    }

    pub fn set_can_drop(&self, can_drop: bool) {
        if self.imp().can_drop.get() == can_drop {
            return;
        }
        self.lookup_action("hint")
            .unwrap()
            .downcast::<gio::SimpleAction>()
            .unwrap()
            .set_enabled(!can_drop);
        self.lookup_action("drop")
            .unwrap()
            .downcast::<gio::SimpleAction>()
            .unwrap()
            .set_enabled(can_drop);
        self.imp().can_drop.set(can_drop);
        let hint_or_drop = self.imp().hint_or_drop.get();
        if can_drop {
            hint_or_drop.set_tooltip_text(Some(&*gettext("Drop")));
            hint_or_drop.set_action_name(Some("win.drop"));
            hint_or_drop.set_icon_name("object-select-symbolic");
        } else {
            hint_or_drop.set_tooltip_text(Some(&*gettext("Hint")));
            hint_or_drop.set_action_name(Some("win.hint"));
            hint_or_drop.set_icon_name("lightbulb-symbolic");
        }
    }

    pub fn set_hint_drop_enabled(&self, enabled: bool) {
        self.lookup_action("hint")
            .unwrap()
            .downcast::<gio::SimpleAction>()
            .unwrap()
            .set_enabled((!self.imp().can_drop.get()) && enabled);
        self.lookup_action("drop")
            .unwrap()
            .downcast::<gio::SimpleAction>()
            .unwrap()
            .set_enabled(self.imp().can_drop.get() && enabled);
    }

    pub fn set_moves(&self, moves: usize) {
        if self.imp().block_scoring.get() {
            return;
        }
        self.imp().moves.set(moves);
        self.imp()
            .game_title
            .set_subtitle(
                /* Translators: {n_moves} is the number of moves the user has made, it should remain untranslated */
                &gettext("{n_moves} Moves")
                .replace("{n_moves}", &moves.to_string())
            );
    }

    fn clock_tick(&self) {
        if !self.imp().update_clock.get() {
            return;
        }
        let mut wait = 0f64;
        let mut elapsed = 0f64;
        while wait <= 0f64 {
            elapsed = (std::time::Instant::now()
                .duration_since(self.imp().start_time.get().unwrap())
                + self.imp().elapsed_time.get())
            .as_secs_f64();
            wait = (elapsed.floor() + 1.0) - elapsed;
        }

        glib::timeout_add_local_once(
            std::time::Duration::from_secs_f64(wait),
            glib::clone!(
                #[weak(rename_to=this)]
                self,
                move || this.clock_tick(),
            ),
        );

        let elapsed = elapsed as u64;
        let hours = elapsed / 3600;
        let minutes = (elapsed - hours * 3600) / 60;
        let seconds = elapsed - hours * 3600 - minutes * 60;
        let clock;
        if hours > 0 {
            clock = format!("{hours:02}:{minutes:02}:{seconds:02}");
        } else {
            clock = format!("{minutes:02}:{seconds:02}");
        }

        self.imp().game_title.set_subtitle(&clock);
    }

    pub fn stop_clock(&self) {
        if self.imp().start_time.get().is_none() {
            return; // Clock is not running
        }
        self.imp().update_clock.set(false);
        self.imp().elapsed_time.set(
            std::time::Instant::now().duration_since(self.imp().start_time.get().unwrap())
                + self.imp().elapsed_time.get(),
        );
        self.imp().start_time.set(None);
    }

    fn setup_time_or_moves(&self, time: f64) {
        if runtime::TIME_SCORES.get() {
            self.imp().start_time.set(Some(std::time::Instant::now()));
            self.imp()
                .elapsed_time
                .set(std::time::Duration::from_secs_f64(time));
            self.imp().game_title.set_subtitle("00:00");
            self.imp().update_clock.set(true);
            self.clock_tick();
            self.imp().block_scoring.set(false);
        } else {
            self.imp().block_scoring.set(false);
            self.set_moves(0);
        }
    }

    fn category_for_id(game_id: &str) -> Option<lggs::ScoresCategory> {
        Some(lggs::ScoresCategory::new(
            game_id,
            &games::try_game_name(game_id)?,
        ))
    }

    fn current_category(&self) -> Option<lggs::ScoresCategory> {
        let game_id = self.imp().recent_game_id.take()?;
        self.imp().recent_game_id.set(Some(game_id.clone()));
        Some(Self::category_for_id(&game_id).unwrap())
    }

    fn show_scores(&self) {
        self.scores()
            .unwrap()
            .present_dialog(self, self.current_category().as_ref());
    }

    pub fn set_current_seed(&self, seed: u32) {
        self.imp().current_seed.set(seed);
        glib::random_set_seed(seed);
    }

    fn old_save_file() -> std::path::PathBuf {
        let mut path = glib::user_data_dir();
        path.push("unfinished_game");
        path
    }

    fn save_dir() -> std::path::PathBuf {
        let mut path = glib::user_data_dir();
        path.push("unfinished_games");
        path
    }

    fn compile_save(&self) -> GameSave {
        debug_assert!(games::game_loaded());
        debug_assert!(!self.imp().new_game_is_safe.get());

        let time = if runtime::TIME_SCORES.get() {
            self.stop_clock();
            self.imp().elapsed_time.get().as_secs_f64()
        } else {
            -1f64
        };
        let game_id = self.imp().recent_game_id.take().unwrap();
        let (history, undo_history) = runtime::save_history();
        GameSave {
            game_id,
            seed: self.imp().current_seed.get(),
            time,
            history,
            undo_history,
            redeals: runtime::n_redeals(),
        }
    }

    fn write_save(&self, save: &GameSave) -> std::io::Result<std::path::PathBuf> {
        use std::io::prelude::*;
        let mut path = Self::save_dir();

        if let Ok(dir) = std::fs::read_dir(&path) {
            let mut n_entries = 0;
            let mut earliest_entry = None;

            for entry in dir {
                if let Ok(entry) = entry {
                    n_entries += 1;
                    let path = entry.path();
                    if let Some(ref other_entry) = earliest_entry {
                        if other_entry > &path {
                            earliest_entry = Some(path);
                        }
                    } else {
                        earliest_entry = Some(path);
                    }
                }
            }

            if n_entries >= 4 {
                let unfinished_list = self.imp().unfinished_list.get();
                let mut maybe_child = unfinished_list.first_child();
                let delete_path = earliest_entry.unwrap();

                while let Some(ref child) = maybe_child {
                    if *child.widget_name() == *delete_path.to_string_lossy() {
                        unfinished_list.remove(child);
                        break;
                    }

                    maybe_child = child.next_sibling();
                }
                std::fs::remove_file(&delete_path)?;
            }
        } else {
            std::fs::create_dir(&path)?;
        }

        let time = std::time::SystemTime::now()
            .duration_since(std::time::UNIX_EPOCH)
            .map_err(|e| std::io::Error::other(e))?;

        path.push(time.as_millis().to_string());

        let file = std::fs::File::create(&path)?;
        let mut writer = std::io::BufWriter::new(file);

        let serial = serde_json::to_string(&save)?;
        writer.write(&serial.as_bytes())?;
        Ok(path)
    }

    pub fn save_game(&self) -> std::io::Result<()> {
        if games::game_loaded() && !self.imp().new_game_is_safe.get() && runtime::history_len() > 0
        {
            self.write_save(&self.compile_save())?;
        }
        Ok(())
    }

    fn read_saves() -> Vec<(GameSave, std::path::PathBuf)> {
        fn try_file(
            file: &std::fs::File,
            path: &std::path::PathBuf,
            saves: &mut Vec<(GameSave, std::path::PathBuf)>,
        ) -> bool {
            match SolitaireWindow::read_save(file) {
                Ok(save) => saves.push((save, path.clone())),
                Err(e) => {
                    if e.kind() == std::io::ErrorKind::InvalidData {
                        return false;
                    } else {
                        glib::g_warning!("solitaire", "Failed to load game save: {e}")
                    }
                }
            }

            true
        }

        let mut saves = Vec::new();
        let old_save_file = Self::old_save_file();

        if let Ok(file) = std::fs::File::open(&old_save_file)
            && !try_file(&file, &old_save_file, &mut saves)
            && let Ok(old_save) = Self::read_old_save(&file)
        {
            saves.push((
                GameSave {
                    game_id: old_save.game_id,
                    seed: old_save.seed,
                    time: old_save.time,
                    history: old_save.history,
                    undo_history: old_save.undo_history,
                    redeals: 0,
                },
                old_save_file,
            ));
        }

        if let Ok(dir) = std::fs::read_dir(Self::save_dir()) {
            for entry in dir {
                if let Ok(entry) = entry
                    && let Ok(file) = std::fs::File::open(entry.path())
                {
                    try_file(&file, &entry.path(), &mut saves);
                }
            }
        }

        saves
    }

    fn read_save(file: &std::fs::File) -> std::io::Result<GameSave> {
        use std::io::prelude::*;
        let mut reader = std::io::BufReader::new(file);
        let mut serial = String::new();

        reader.read_to_string(&mut serial)?;
        serde_json::from_str::<GameSave>(&serial)
            .map_err(|e| std::io::Error::new(std::io::ErrorKind::InvalidData, e))
    }

    fn read_old_save(file: &std::fs::File) -> std::io::Result<OldGameSave> {
        use std::io::prelude::*;
        let mut reader = std::io::BufReader::new(file);
        let mut serial = String::new();

        reader.read_to_string(&mut serial)?;
        serde_json::from_str::<OldGameSave>(&serial)
            .map_err(|e| std::io::Error::new(std::io::ErrorKind::InvalidData, e))
    }

    pub fn save_size(&self) -> Result<(), glib::error::BoolError> {
        let settings = gio::Settings::new(crate::config::APP_ID);
        let maximized = self.is_maximized();
        if !maximized {
            settings.set_int("window-width", self.width())?;
            settings.set_int("window-height", self.height())?;
        }
        settings.set_boolean("maximized", maximized)?;
        Ok(())
    }

    pub fn change_theme(&self, theme: &str) {
        use crate::renderer;

        if games::game_loaded() && theme != renderer::ACTIVE_THEME.with_borrow(|t| t.clone()) {
            renderer::load_card_textures(
                RootExt::display(self).monitors(),
                renderer::theme_for_name(&theme),
            );

            let textures = renderer::TEXTURES.with_borrow(|t| t.clone());
            let mut next_stack = self.get_gameboard().first_child();
            let back_texture = textures.last().unwrap();

            while let Some(widget) = next_stack {
                let card_stack = widget.downcast::<CardStack>().unwrap();
                let mut next_card = card_stack.first_card();

                while let Some(card) = next_card {
                    let texture = textures[card.card_id() as usize].to_owned();
                    let picture = card
                        .first_child()
                        .unwrap()
                        .downcast::<gtk::Picture>()
                        .unwrap();

                    if card.is_face_up() {
                        picture.set_paintable(Some(&texture));
                    } else {
                        picture.set_paintable(Some(back_texture));
                    }

                    card.imp().texture.set(Some(texture));

                    if let Some(widget) = card.next_sibling() {
                        next_card = Some(widget.downcast::<Card>().unwrap());
                    } else {
                        next_card = None;
                    }
                }
                next_stack = card_stack.next_sibling();
            }
            renderer::ACTIVE_THEME.replace(theme.to_string());
        }
    }
}
