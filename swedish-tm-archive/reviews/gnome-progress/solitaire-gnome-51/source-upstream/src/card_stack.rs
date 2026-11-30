/* card_stack.rs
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

use crate::{card::Card, games, renderer, runtime, transfer_card_stack::TransferCardStack};
use gettextrs::gettext;
use gtk::{DragSource, GestureClick, gdk, glib};
use gtk::{prelude::*, subclass::prelude::*};
use std::cell::Cell;

pub enum StackType {
    Stock,
    Waste,
    Tableau,
    Foundation,
    Cell,
    Pyramid,
}

mod imp {
    use super::*;

    #[derive(Default, Debug, glib::Properties)]
    #[properties(wrapper_type = super::CardStack)]
    pub struct CardStack {
        pub fan_cards: Cell<bool>,
        pub v_offset: Cell<u32>,
        pub index: Cell<usize>,
        pub use_press: Cell<bool>,
    }

    #[glib::object_subclass]
    impl ObjectSubclass for CardStack {
        const NAME: &'static str = "CardStack";
        type Type = super::CardStack;
        type ParentType = gtk::Widget;

        fn class_init(klass: &mut Self::Class) {
            klass.set_css_name("card-stack");
        }
    }

    #[glib::derived_properties]
    impl ObjectImpl for CardStack {
        fn constructed(&self) {
            self.parent_constructed();
            let this = self.obj();

            this.set_focusable(true);
            this.set_accessible_role(gtk::AccessibleRole::List);
        }

        fn dispose(&self) {
            while let Some(child) = self.obj().first_child() {
                child.unparent();
            }
        }
    }

    impl WidgetImpl for CardStack {
        fn focus(&self, direction_type: gtk::DirectionType) -> bool {
            let focus_child = self.obj().focus_child();
            if let Some(focus_child) = focus_child {
                if focus_child.child_focus(direction_type) {
                    return true;
                }
                if self.fan_cards.get() == false {
                    return false;
                }
                if (direction_type == gtk::DirectionType::Up
                    || direction_type == gtk::DirectionType::TabBackward)
                    && let Some(prev) = focus_child.prev_sibling()
                {
                    prev.grab_focus();
                    return true;
                }
                if (direction_type == gtk::DirectionType::Down
                    || direction_type == gtk::DirectionType::TabForward)
                    && let Some(next) = focus_child.next_sibling()
                {
                    next.grab_focus();
                    return true;
                }
            } else {
                if let Some(child) = self.obj().last_card() {
                    if child.is_focus() {
                        return false;
                    }
                    child.grab_focus();
                    return true;
                } else if !self.obj().is_focus() {
                    self.grab_focus();
                    return true;
                }
            }
            false
        }

        fn size_allocate(&self, width: i32, height: i32, _baseline: i32) {
            let widget = self.obj();
            let children = widget.observe_children();
            let child_count = children.n_items();
            let height_f = height as f32;
            let width_f = width as f32;
            let stack_aspect = height_f / width_f;
            let card_aspect = renderer::ASPECT.get();
            let allocation_height;
            let allocation_width;

            if self.fan_cards.get() == true {
                if stack_aspect < card_aspect {
                    // RTL stacks
                    allocation_width = (height_f / stack_aspect) as i32;
                    allocation_height = height;
                } else {
                    allocation_width = width;
                    allocation_height = (width_f * card_aspect) as i32;
                }
                let vertical_offset;
                if child_count < 3 {
                    vertical_offset = 0;
                } else {
                    vertical_offset = std::cmp::min(
                        (height - allocation_height) / (child_count as i32 - 2),
                        allocation_height / 5,
                    ) as u32;
                }

                widget
                    .first_child()
                    .unwrap()
                    .downcast::<gtk::Widget>()
                    .unwrap()
                    .size_allocate(
                        &gtk::Allocation::new(2, 2, allocation_width - 4, allocation_height - 4),
                        -1,
                    );
                for i in 1..child_count {
                    if let Some(child) = children.item(i)
                        && let Ok(card) = child.downcast::<gtk::Widget>()
                    {
                        let y_pos = ((i - 1) * vertical_offset) as i32;
                        let allocation =
                            gtk::Allocation::new(0, y_pos, allocation_width, allocation_height); // FIXME: implement RTL logic
                        card.size_allocate(&allocation, -1);
                    }
                }
                self.v_offset.set(vertical_offset);
            } else {
                allocation_width = width;
                allocation_height = (width_f * card_aspect) as i32;
                widget
                    .first_child()
                    .unwrap()
                    .downcast::<gtk::Widget>()
                    .unwrap()
                    .size_allocate(
                        &gtk::Allocation::new(2, 2, allocation_width - 4, allocation_height - 4),
                        -1,
                    );
                for i in 1..child_count {
                    if let Some(child) = children.item(i)
                        && let Ok(card) = child.downcast::<gtk::Widget>()
                    {
                        let allocation =
                            gtk::Allocation::new(0, 0, allocation_width, allocation_height);
                        card.size_allocate(&allocation, -1);
                    }
                }
            }
        }
    }
}

glib::wrapper! {
    pub struct CardStack(ObjectSubclass<imp::CardStack>)
        @extends gtk::Widget,
        @implements gtk::Accessible, gtk::Buildable, gtk::ConstraintTarget;
}

impl CardStack {
    fn user_stack_name(stack_type: StackType) -> String {
        use StackType::*;
        match stack_type {
            Stock => gettext("Stock stack"),
            Waste => gettext("Waste stack"),
            Tableau => gettext("Tableau stack"),
            Foundation => gettext("Foundation stack"),
            Cell => gettext("Cell stack"),
            Pyramid => gettext("Pyramid stack"),
        }
    }
    pub fn new(stack_type: StackType, fan_cards: bool) -> Self {
        let this: CardStack = glib::Object::new();
        this.imp().fan_cards.set(fan_cards);
        this.imp().index.set(runtime::add_stack(&this));

        this.update_property(&[gtk::accessible::Property::Description(
            &Self::user_stack_name(stack_type),
        )]);

        let placeholder = gtk::Picture::new();
        placeholder.add_css_class("stack-placeholder");
        placeholder.insert_before(&this, None::<&gtk::Widget>);

        let click = GestureClick::new();

        use std::sync::atomic::AtomicBool;
        static CAN_PRESS: AtomicBool = AtomicBool::new(false);

        click.connect_pressed(glib::clone!(
            #[weak]
            this,
            move |_click, _n_press, _x, _y| {
                CAN_PRESS.store(this.n_cards() == 0, std::sync::atomic::Ordering::SeqCst);
            }
        ));

        click.connect_released(glib::clone!(
            #[weak]
            this,
            move |_click, _n_press, _x, _y| {
                if CAN_PRESS.load(std::sync::atomic::Ordering::Relaxed) {
                    this.press();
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
                if key == gdk::Key::space {
                    if this.n_cards() == 0 {
                        this.press();
                    }
                    return glib::Propagation::Stop;
                }
                glib::Propagation::Proceed
            }
        ));
        this.add_controller(press);

        this
    }

    pub fn enable_drop(&self) {
        let drop_target =
            gtk::DropTarget::new(TransferCardStack::static_type(), gdk::DragAction::MOVE);
        drop_target.connect_drop(|drop, val, _x, _y| {
            let to_stack = drop.widget().unwrap().downcast::<CardStack>().unwrap();
            if let Ok(transfer_stack) = val.get::<TransferCardStack>() {
                if games::verify_drop(&transfer_stack, &to_stack) {
                    let destination_index = to_stack.n_cards();
                    to_stack.merge_stack(&transfer_stack);
                    let mut move_ = runtime::Move {
                        origin_stack: transfer_stack.imp().origin.get(),
                        origin_index: transfer_stack.imp().split_pos.get(),
                        destination_stack: to_stack.index(),
                        destination_index,
                        instruction: runtime::MoveInstruction::None,
                        flip_index: None,
                    };
                    games::drag_completed(
                        &runtime::get_stack(transfer_stack.imp().origin.get()).unwrap(),
                        &to_stack,
                        &mut move_,
                    );
                    runtime::add_to_history(move_);
                    return true;
                } else {
                    return false;
                }
            } else {
                glib::g_warning!(
                    "solitaire",
                    "dropped a non-TransferCardStack onto a CardStack"
                );
                return false;
            }
        });
        self.add_controller(drop_target);
    }

    pub fn set_use_press(&self, use_press: bool) {
        self.imp().use_press.set(use_press);
        if use_press {
            self.set_cursor_from_name(Some("pointer"));
        } else {
            self.set_cursor_from_name(Some("default"));
        }
    }

    pub fn split_to_new_on(&self, pos: usize) -> TransferCardStack {
        let children = self.observe_children();
        let total_children = children.n_items();
        let new_stack = TransferCardStack::new();
        let v_offset = self.imp().v_offset.get();
        new_stack.imp().v_offset.set(v_offset);
        new_stack.imp().origin.set(self.index());
        new_stack.imp().split_pos.set(pos); // This pos is card-only
        let pos = pos as u32 + 1;

        {
            let card = self.last_card().unwrap();
            let children_i = (total_children - pos) as i32;
            let height =
                (card.height() as f64 * 1.125) as i32 + (v_offset as i32 * (children_i - 1));
            new_stack.set_height_request(height);
            new_stack.set_width_request((card.width() as f64 * 1.125) as i32);
        }

        for _ in pos..total_children {
            let child = children
                .item(pos)
                .expect("Failed to get child from CardStack");
            let card = child
                .downcast::<Card>()
                .expect("Child is not a Card (split:1)");
            self.remove_card(&card);
            new_stack.add_card(&card);
        }
        self.queue_resize();

        new_stack
    }

    pub fn merge_stack(&self, stack: &TransferCardStack) {
        let items = stack.observe_children().n_items();
        for _i in 0..items {
            let child = stack
                .first_child()
                .expect("Failed to get first child from CardStack");
            let card = child
                .downcast::<Card>()
                .expect("Child is not a Card (merge)");
            stack.remove_card(&card);
            self.add_card(&card);
        }
        self.queue_resize();
        stack.unrealize();
    }

    pub fn add_card(&self, card: &Card) {
        self.first_child().unwrap().set_visible(false);
        if card.parent().is_none() {
            if !self.imp().fan_cards.get()
                && let Some(last_card) = self.last_card()
            {
                last_card.set_visible(false);
            }
            card.insert_before(self, None::<&gtk::Widget>);
        } else {
            glib::g_warning!(
                "solitaire",
                "Attempted to add a widget that already has a parent"
            );
        }
    }

    pub fn remove_child_controllers(&self) {
        let controllers = self.observe_controllers();
        for obj in &controllers {
            if let Ok(controller) = obj.unwrap().downcast::<gtk::EventController>() {
                self.remove_controller(&controller);
            }
        }
    }

    pub fn face_up_top_card(&self) {
        if let Some(widget) = self.last_card() {
            let card = widget
                .downcast::<Card>()
                .expect("Child is not a Card (flip)");
            card.flip_to_face();
        }
    }

    pub fn face_down_top_card(&self) {
        if let Some(widget) = self.last_card() {
            let card = widget
                .downcast::<Card>()
                .expect("Child is not a Card (flip)");
            card.flip_to_back();
        }
    }

    pub fn add_drag_to_card(&self, card: &Card) {
        let drag_source = DragSource::builder().actions(gdk::DragAction::MOVE).build();

        drag_source.connect_prepare(|src, x, y| {
            let card = src.widget().unwrap().downcast::<Card>().unwrap();
            let stack = card.parent().unwrap().downcast::<CardStack>().unwrap();

            if !stack.imp().fan_cards.get() && card != stack.last_card().unwrap() {
                return None;
            }

            if games::verify_drag(&card, &stack) {
                card.deselect();
                let move_stack = stack.split_to_new_on(stack.card_pos(&card).unwrap());
                move_stack.imp().drag_x.set((x * 1.125) as i32 + 15);
                move_stack.imp().drag_y.set((y * 1.125) as i32 + 15);
                let value = move_stack.to_value();

                Some(gdk::ContentProvider::for_value(&value))
            } else {
                None
            }
        });

        drag_source.connect_drag_begin(|_src, drag| {
            let icon = gtk::DragIcon::for_drag(drag);
            let provider = drag.content();
            let value = provider.value(TransferCardStack::static_type()).unwrap();

            if let Ok(original_stack) = value.get::<TransferCardStack>() {
                use adw::prelude::*;
                let bin = adw::Bin::new();
                bin.set_width_request(original_stack.width_request() + 30);
                bin.set_height_request(original_stack.height_request() + 30);
                original_stack.add_css_class("dragging");
                original_stack.set_halign(gtk::Align::Center);
                original_stack.set_valign(gtk::Align::Center);
                bin.set_child(Some(&original_stack));
                icon.set_child(Some(&bin));
                drag.set_hotspot(
                    original_stack.imp().drag_x.get(),
                    original_stack.imp().drag_y.get(),
                );
            }
        });

        drag_source.connect_drag_cancel(|_src, drag, _reason| {
            let provider = drag.content();
            let value = provider.value(TransferCardStack::static_type()).unwrap();
            if let Ok(drag_stack) = value.get::<TransferCardStack>() {
                let origin = runtime::get_stack(drag_stack.imp().origin.get())
                    .expect("drag_recovery: Failed to get origin stack");
                origin.merge_stack(&drag_stack);
            }
            true
        });

        card.add_controller(drag_source);
    }

    pub fn solver_stack(&self) -> Vec<u8> {
        let mut solver_cards = Vec::new();
        let children = self.observe_children();
        let total_children = children.n_items();
        for i in 1..total_children {
            let child = children
                .item(i)
                .expect("Failed to get child from CardStack");
            let card = child
                .downcast::<Card>()
                .expect("Child is not a Card (get_solver_stack)");
            solver_cards.push(games::solver::card_id_to_solver(
                card.card_id(),
                !card.imp().is_face_up.get(),
            ));
        }
        solver_cards
    }

    pub fn remove_card(&self, card: &Card) {
        if card == &self.first_card().unwrap() {
            self.first_child().unwrap().set_visible(true);
        }
        card.unparent();
        if !self.imp().fan_cards.get()
            && let Some(last_card) = self.last_card()
        {
            last_card.set_visible(true);
        }
    }

    pub fn is_empty(&self) -> bool {
        self.observe_children().n_items() == 1
    }

    pub fn last_card(&self) -> Option<Card> {
        self.last_child()?.downcast::<Card>().ok()
    }

    pub fn first_card(&self) -> Option<Card> {
        self.observe_children().item(1)?.downcast::<Card>().ok()
    }

    pub fn n_cards(&self) -> usize {
        self.observe_children().n_items() as usize - 1
    }

    pub fn get_card(&self, index: usize) -> Option<Card> {
        self.observe_children()
            .item(index as u32 + 1)?
            .downcast::<Card>()
            .ok()
    }

    pub fn card_pos(&self, card: &Card) -> Option<usize> {
        let mut child = self.first_child()?;
        let mut index = 0;
        loop {
            if &child == card {
                return Some(index - 1);
            }
            if let Some(next) = child.next_sibling() {
                child = next;
                index += 1;
            } else {
                return None;
            }
        }
    }

    pub fn index(&self) -> usize {
        self.imp().index.get()
    }

    // Returns if stack_click was called
    pub fn press(&self) -> bool {
        if self.is_empty() {
            let game_board = crate::window::SolitaireWindow::get_window()
                .unwrap()
                .get_gameboard();
            if let Some(selected) = game_board.selected_card() {
                let origin = selected.stack().unwrap();
                if games::verify_drag(&selected, &origin) {
                    let origin_pos = origin.card_pos(&selected).unwrap();
                    let transfer = origin.split_to_new_on(origin_pos);
                    if games::verify_drop(&transfer, self) {
                        use crate::{runtime, runtime::MoveInstruction};
                        self.merge_stack(&transfer);
                        let mut move_ = runtime::create_move(
                            origin.index(),
                            origin_pos,
                            self.index(),
                            MoveInstruction::None,
                        );
                        games::drag_completed(&origin, self, &mut move_);
                        runtime::add_to_history(move_);
                        selected.deselect();
                        return false;
                    } else {
                        origin.merge_stack(&transfer);
                    }
                }
                selected.deselect();
            }
        }

        if self.imp().use_press.get() {
            let click_used = games::stack_click(&self);
            if let Some(card) = self.last_card() {
                card.grab_focus();
            }
            return click_used;
        }
        false
    }
}
