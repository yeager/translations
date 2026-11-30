/* game_row.rs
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

use crate::{games, window::SolitaireWindow};
use adw::prelude::*;
use adw::subclass::prelude::*;
use gettextrs::gettext;
use gtk::glib;
use std::cell::{Cell, RefCell};

mod imp {
    use super::*;

    #[derive(Default, glib::Properties)]
    #[properties(wrapper_type = super::GameRow)]
    pub struct GameRow {
        #[property(get, set)]
        pub name: RefCell<String>,
        pub save_path: RefCell<Option<std::path::PathBuf>>,
        pub delete_undone: Cell<bool>,
    }

    #[glib::object_subclass]
    impl ObjectSubclass for GameRow {
        const NAME: &'static str = "GameRow";
        type ParentType = adw::ActionRow;
        type Type = super::GameRow;
    }

    #[glib::derived_properties]
    impl ObjectImpl for GameRow {
        fn signals() -> &'static [glib::subclass::Signal] {
            use glib::subclass::Signal;
            use std::sync::OnceLock;

            static SIGNALS: OnceLock<Vec<Signal>> = OnceLock::new();

            SIGNALS.get_or_init(|| {
                vec![
                    Signal::builder("start-delete").build(),
                    Signal::builder("finish-delete")
                        .param_types([std::path::PathBuf::static_type()])
                        .build(),
                    Signal::builder("undo-delete").build(),
                ]
            })
        }
    }

    impl WidgetImpl for GameRow {}

    impl ListBoxRowImpl for GameRow {}

    impl PreferencesRowImpl for GameRow {}

    impl ActionRowImpl for GameRow {}
}

glib::wrapper! {
    pub struct GameRow(ObjectSubclass<imp::GameRow>)
        @extends gtk::Widget, gtk::ListBoxRow, adw::PreferencesRow, adw::ActionRow,
        @implements gtk::Accessible, gtk::Actionable, gtk::Buildable, gtk::ConstraintTarget;
}

impl GameRow {
    fn finish_row(&self, name: &str, subtitle: &str) {
        let icon = gtk::Image::from_icon_name("go-next-symbolic");

        icon.set_valign(gtk::Align::Center);
        self.add_suffix(&icon);
        self.set_activatable(true);
        self.set_title(name);
        self.set_name(name.to_string());
        self.set_subtitle(subtitle);
    }

    pub fn new(game_id: &str) -> Self {
        let this = glib::Object::new::<Self>();

        this.finish_row(
            &games::game_name(&game_id),
            &games::game_description(&game_id),
        );

        this
    }

    pub fn new_unfinished(game_id: &str, path: std::path::PathBuf) -> Self {
        let this = glib::Object::new::<Self>();
        let delete_game = gtk::Button::from_icon_name("user-trash-symbolic");
        let game_name = &games::game_name(&game_id);

        delete_game.set_valign(gtk::Align::Center);
        delete_game.add_css_class("flat");
        delete_game.set_tooltip_text(
            /* Translators: {game_name} is the of the game that will be deleted, it should remain untranslated */
            Some(&gettext("Delete ‘{game_name}’").replace("{game_name}", game_name))
        );

        delete_game.connect_clicked(glib::clone!(
            #[weak]
            this,
            move |_| this.delete_game_clicked()
        ));

        this.add_suffix(&delete_game);
        this.finish_row(game_name, &games::game_description(&game_id));
        this.imp().save_path.replace(Some(path));

        this
    }

    fn delete_game_clicked(&self) {
        let window = SolitaireWindow::get_window().unwrap();

        self.emit_by_name::<()>("start-delete", &[]);

        let toast = adw::Toast::new(
            /* Translators: {game_name} is the of the game that was deleted, it should remain untranslated */
            &gettext("‘{game_name}’ deleted").replace("{game_name}", &self.name()),
        );

        toast.set_button_label(Some(&gettextrs::pgettext("undo deletion", "_Undo")));

        self.imp().delete_undone.set(false);

        toast.connect_button_clicked(glib::clone!(
            #[weak(rename_to=this)]
            self,
            move |_toast| {
                this.imp().delete_undone.set(true);
                this.emit_by_name::<()>("undo-delete", &[]);
            }
        ));

        toast.connect_dismissed(glib::clone!(
            #[weak(rename_to=this)]
            self,
            move |_toast| {
                if !this.imp().delete_undone.get() {
                    this.emit_by_name::<()>("finish-delete", &[&this.imp().save_path.take()]);
                }
            }
        ));

        window.imp().toast_overlay.get().add_toast(toast);
    }
}
