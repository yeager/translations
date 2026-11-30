/* card.rs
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

use crate::{card_stack::CardStack, games, renderer};
use gettextrs::gettext;
use gtk::{gdk, glib};
use gtk::{prelude::*, subclass::prelude::*};
use std::cell::{Cell, RefCell};

mod imp {
    use super::*;

    #[derive(Default, glib::Properties)]
    #[properties(wrapper_type = super::Card)]
    pub struct Card {
        pub texture: Cell<Option<gdk::MemoryTexture>>,
        #[property(get)]
        pub is_face_up: Cell<bool>,
        #[property(get)]
        pub card_id: Cell<u8>,
        #[property(get, set)]
        pub use_double_press: Cell<bool>,
        #[property(get)]
        pub card_name: RefCell<String>,
    }

    #[glib::object_subclass]
    impl ObjectSubclass for Card {
        const NAME: &'static str = "Card";
        type Type = super::Card;
        type ParentType = gtk::Widget;

        fn class_init(klass: &mut Self::Class) {
            klass.set_css_name("card");
        }
    }

    #[glib::derived_properties]
    impl ObjectImpl for Card {
        fn dispose(&self) {
            self.obj().first_child().unwrap().unparent();
        }
    }
    impl WidgetImpl for Card {
        fn focus(&self, _direction_type: gtk::DirectionType) -> bool {
            if !self.obj().is_focus() {
                self.grab_focus();
                true
            } else {
                false
            }
        }

        fn measure(&self, orientation: gtk::Orientation, for_size: i32) -> (i32, i32, i32, i32) {
            if orientation == gtk::Orientation::Horizontal {
                if for_size == -1 {
                    (40, 40, -1, -1)
                } else {
                    self.obj()
                        .first_child()
                        .unwrap()
                        .measure(orientation, for_size)
                }
            } else {
                if for_size == -1 {
                    (50, 70, -1, -1)
                } else {
                    self.obj()
                        .first_child()
                        .unwrap()
                        .measure(orientation, for_size)
                }
            }
        }

        fn size_allocate(&self, width: i32, height: i32, _baseline: i32) {
            self.obj()
                .first_child()
                .unwrap()
                .allocate(width, height, -1, None);
        }
    }
}

glib::wrapper! {
    pub struct Card(ObjectSubclass<imp::Card>)
        @extends gtk::Widget,
        @implements gtk::Accessible, gtk::Buildable, gtk::ConstraintTarget;
}

impl Card {
    fn user_card_name(card_id: i32) -> String {
        let card_names = [
            gettext("Ace of Clubs"),
            gettext("Two of Clubs"),
            gettext("Three of Clubs"),
            gettext("Four of Clubs"),
            gettext("Five of Clubs"),
            gettext("Six of Clubs"),
            gettext("Seven of Clubs"),
            gettext("Eight of Clubs"),
            gettext("Nine of Clubs"),
            gettext("Ten of Clubs"),
            gettext("Jack of Clubs"),
            gettext("Queen of Clubs"),
            gettext("King of Clubs"),
            gettext("Ace of Diamonds"),
            gettext("Two of Diamonds"),
            gettext("Three of Diamonds"),
            gettext("Four of Diamonds"),
            gettext("Five of Diamonds"),
            gettext("Six of Diamonds"),
            gettext("Seven of Diamonds"),
            gettext("Eight of Diamonds"),
            gettext("Nine of Diamonds"),
            gettext("Ten of Diamonds"),
            gettext("Jack of Diamonds"),
            gettext("Queen of Diamonds"),
            gettext("King of Diamonds"),
            gettext("Ace of Hearts"),
            gettext("Two of Hearts"),
            gettext("Three of Hearts"),
            gettext("Four of Hearts"),
            gettext("Five of Hearts"),
            gettext("Six of Hearts"),
            gettext("Seven of Hearts"),
            gettext("Eight of Hearts"),
            gettext("Nine of Hearts"),
            gettext("Ten of Hearts"),
            gettext("Jack of Hearts"),
            gettext("Queen of Hearts"),
            gettext("King of Hearts"),
            gettext("Ace of Spades"),
            gettext("Two of Spades"),
            gettext("Three of Spades"),
            gettext("Four of Spades"),
            gettext("Five of Spades"),
            gettext("Six of Spades"),
            gettext("Seven of Spades"),
            gettext("Eight of Spades"),
            gettext("Nine of Spades"),
            gettext("Ten of Spades"),
            gettext("Jack of Spades"),
            gettext("Queen of Spades"),
            gettext("King of Spades"),
            gettext("Red Joker"),
            gettext("Black Joker"),
        ];
        card_names[card_id as usize].to_owned()
    }

    fn setup(&self, id: i32, texture: gdk::MemoryTexture) {
        self.set_sensitive(true);
        self.set_can_focus(true);
        self.imp().card_id.set(id as u8);
        let picture = gtk::Picture::new();
        picture.set_paintable(Some(&texture));
        picture.set_focusable(false);
        picture.set_parent(self);
        self.imp().texture.set(Some(texture));
        self.imp().is_face_up.set(true);

        self.set_focusable(true);
        self.set_accessible_role(gtk::AccessibleRole::ListItem);
        self.imp().card_name.replace(Self::user_card_name(id));
        self.update_property(&[gtk::accessible::Property::Label(&self.card_name())]);
    }

    pub fn new(id: i32, texture: gdk::MemoryTexture) -> Self {
        let this: Card = glib::Object::new();
        this.setup(id, texture);

        let click = gtk::GestureClick::new();
        let double_click_time =
            std::time::Duration::from_millis(this.settings().gtk_double_click_time() as u64);
        let last_click: Cell<Option<std::time::Instant>> = Cell::new(None);

        click.connect_released(glib::clone!(
            #[weak]
            this,
            move |_click, _n_press, _x, _y| {
                use std::time::Instant;

                /* HACK: calculate double-click ourselves because our CSS does not work well with GTK input */
                if let Some(time) = last_click.get()
                    && time.elapsed() <= double_click_time
                {
                    this.deselect();
                    if !this.use_double_press() {
                        return;
                    }
                    let stack = this.stack().unwrap();
                    games::on_double_click(&this, &stack);
                    if let Some(card) = stack.last_card() {
                        card.grab_focus();
                    }
                    last_click.set(None);
                } else {
                    last_click.set(Some(Instant::now()));
                    this.select();
                }
            }
        ));
        this.add_controller(click);

        let press = gtk::EventControllerKey::new();
        press.connect_key_pressed(glib::clone!(
            #[weak]
            this,
            #[upgrade_or]
            glib::Propagation::Stop,
            move |_key_controller, key, _keycode, _mods| {
                match key {
                    gdk::Key::space => {
                        this.select();
                        glib::Propagation::Stop
                    }
                    gdk::Key::Return => {
                        if !this.use_double_press() {
                            return glib::Propagation::Proceed;
                        }
                        let stack = this.stack().unwrap();
                        this.deselect();
                        games::on_double_click(&this, &stack);
                        if let Some(card) = stack.last_card() {
                            card.grab_focus();
                        }
                        glib::Propagation::Stop
                    }
                    _ => glib::Propagation::Proceed,
                }
            }
        ));
        this.add_controller(press);

        this.connect_state_flags_changed(|card, _| {
            let flags = card.state_flags();
            if (flags & gtk::StateFlags::PRELIGHT) != gtk::StateFlags::NORMAL {
                glib::spawn_future_local(glib::clone!(
                    #[weak]
                    card,
                    async move {
                        let stack = card.stack().unwrap();

                        if stack.imp().use_press.get() {
                            card.set_cursor_from_name(Some("pointer"));
                        } else {
                            if games::verify_drag_async(&card, &stack).await {
                                card.set_cursor_from_name(Some("grab"));
                            } else {
                                card.set_cursor_from_name(Some("default"));
                            }
                        }
                    }
                ));
            }
        });

        this
    }

    pub fn new_without_controllers(id: i32, texture: gdk::MemoryTexture) -> Self {
        let this: Card = glib::Object::new();
        this.setup(id, texture);

        this
    }

    pub fn select(&self) {
        let game_board = crate::window::SolitaireWindow::get_window()
            .unwrap()
            .get_gameboard();
        let mut no_move_performed = true;
        if let Some(selected) = game_board.selected_card() {
            if &selected == self {
                self.deselect();
                return;
            } else {
                if let Some(destination) = self.stack() {
                    let origin = selected.stack().unwrap();
                    if games::verify_drag(&selected, &origin) {
                        let origin_pos = origin.card_pos(&selected).unwrap();
                        let transfer = origin.split_to_new_on(origin_pos);
                        if games::verify_drop(&transfer, &destination) {
                            use crate::{runtime, runtime::Move, runtime::MoveInstruction};
                            let mut move_ = Move {
                                origin_stack: origin.index(),
                                origin_index: origin_pos,
                                destination_stack: destination.index(),
                                destination_index: destination.n_cards(),
                                instruction: MoveInstruction::None,
                                flip_index: None,
                            };
                            destination.merge_stack(&transfer);
                            games::drag_completed(&origin, &destination, &mut move_);
                            runtime::add_to_history(move_);
                            no_move_performed = false;
                        } else {
                            origin.merge_stack(&transfer);
                        }
                    }
                }
                selected.deselect();
            }
        }
        if no_move_performed {
            let stack = self.stack().unwrap();
            if !stack.press() {
                self.add_css_class("selected");
                game_board.imp().selected_card.replace(Some(self.clone()));
                game_board.set_front_child(Some(&stack));
            }
        }
    }

    pub fn deselect(&self) {
        self.remove_css_class("selected");
        let game_board = crate::window::SolitaireWindow::get_window()
            .unwrap()
            .get_gameboard();
        game_board.set_front_child(None::<&gtk::Widget>);
        if let Some(selected) = game_board.selected_card()
            && &selected == self
        {
            game_board.imp().selected_card.replace(None);
        }
    }

    pub fn flip(&self) {
        let is_face_up = self.imp().is_face_up.get();
        let picture = self
            .first_child()
            .unwrap()
            .downcast::<gtk::Picture>()
            .unwrap();
        if is_face_up {
            let back_texture = renderer::TEXTURES.with_borrow(|t| t.last().unwrap().to_owned());
            picture.set_paintable(Some(&back_texture));
            self.update_property(&[gtk::accessible::Property::Label(&gettext("Card Back"))]);
        } else {
            if let Some(face_texture) = self.imp().texture.take() {
                picture.set_paintable(Some(&face_texture));
                self.imp().texture.set(Some(face_texture));
            } else {
                glib::g_critical!("solitaire", "Tried to flip a card with no face texture");
            }
            self.update_property(&[gtk::accessible::Property::Label(&self.card_name())]);
        }
        self.imp().is_face_up.set(!is_face_up);
    }

    pub fn flip_to_face(&self) {
        if !self.is_face_up() {
            self.flip();
        }
    }

    pub fn flip_to_back(&self) {
        if self.is_face_up() {
            self.flip();
        }
    }

    pub fn is_one_rank_above(&self, lower_card: &Card) -> bool {
        let self_rank = self.imp().card_id.get() % 13;
        let lower_rank = lower_card.imp().card_id.get() % 13;
        (lower_rank + 1) == self_rank
    }

    pub fn is_same_suit(&self, other_card: &Card) -> bool {
        (self.imp().card_id.get() / 13) == (other_card.imp().card_id.get() / 13)
    }

    pub fn is_similar_suit(&self, other_card: &Card) -> bool {
        let self_suit = self.imp().card_id.get() / 13;
        let other_suit = other_card.imp().card_id.get() / 13;
        (self_suit == 0 || self_suit == 3) == (other_suit == 0 || other_suit == 3)
    }

    pub fn rank(&self) -> &str {
        let rank = self.imp().card_id.get() % 13;
        games::RANKS[rank as usize]
    }

    pub fn stack(&self) -> Option<CardStack> {
        self.parent()?.downcast::<CardStack>().ok()
    }
}
