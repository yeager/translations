/* transfer_card_stack.rs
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

use crate::{card::Card, renderer};
use gtk::{glib, prelude::*, subclass::prelude::*};
use std::cell::Cell;

mod imp {
    use super::*;

    #[derive(Default, Debug)]
    pub struct TransferCardStack {
        pub origin: Cell<usize>,
        pub split_pos: Cell<usize>,
        pub v_offset: Cell<u32>,
        pub drag_x: Cell<i32>,
        pub drag_y: Cell<i32>,
    }

    #[glib::object_subclass]
    impl ObjectSubclass for TransferCardStack {
        const NAME: &'static str = "TransferCardStack";
        type Type = super::TransferCardStack;
        type ParentType = gtk::Widget;
    }

    impl ObjectImpl for TransferCardStack {}
    impl WidgetImpl for TransferCardStack {
        fn size_allocate(&self, _width: i32, _height: i32, _baseline: i32) {
            let widget = self.obj();
            let children = widget.observe_children();
            let child_count = children.n_items();
            let width = widget.width_request();
            let height = widget.height_request();
            let height_f = height as f32;
            let width_f = width as f32;
            let stack_aspect = height_f / width_f;
            let card_aspect = renderer::ASPECT.get();
            let allocation_height;
            let allocation_width;

            if stack_aspect < card_aspect {
                // RTL stacks
                allocation_width = (height_f / stack_aspect) as i32;
                allocation_height = height;
            } else {
                allocation_width = width;
                allocation_height = (width_f * card_aspect) as i32;
            }

            let vertical_offset = self.v_offset.get();

            for i in 0..child_count {
                if let Some(child) = children.item(i)
                    && let Ok(card) = child.downcast::<gtk::Widget>()
                {
                    let y_pos = (i * vertical_offset) as i32;
                    let allocation =
                        gtk::Allocation::new(0, y_pos, allocation_width, allocation_height);
                    card.size_allocate(&allocation, -1);
                }
            }
        }

        fn unrealize(&self) {
            // Failsafe for when GTK doesn't call drag_cancel
            let obj = self.obj();
            if let Some(_) = obj.first_child() {
                glib::g_critical!(
                    "solitaire",
                    "A TransferCardStack was not merged into any CardStack before it was unrealized.\n\
                                                This is likely due to a faulty DnD operation. Moving cards back to the origin."
                );
                let origin = crate::runtime::get_stack(self.origin.get())
                    .expect("unrealize called with cards recovery: Failed to get origin stack");
                origin.merge_stack(&obj);
            }
            self.parent_unrealize();
        }
    }
}

glib::wrapper! {
    pub struct TransferCardStack(ObjectSubclass<imp::TransferCardStack>)
        @extends gtk::Widget,
        @implements gtk::Accessible, gtk::Buildable, gtk::ConstraintTarget;
}

impl TransferCardStack {
    pub fn new() -> Self {
        glib::Object::new()
    }

    pub fn add_card(&self, card: &Card) {
        if card.parent().is_none() {
            card.insert_before(self, None::<&gtk::Widget>);
        } else {
            glib::g_warning!(
                "solitaire",
                "Attempted to add a widget that already has a parent"
            );
        }
    }

    pub fn is_empty(&self) -> bool {
        self.last_child().is_none()
    }

    pub fn last_card(&self) -> Card {
        self.last_child().unwrap().downcast::<Card>().unwrap()
    }

    pub fn first_card(&self) -> Card {
        self.first_child().unwrap().downcast::<Card>().unwrap()
    }

    pub fn n_cards(&self) -> usize {
        self.observe_children().n_items() as usize
    }

    pub fn get_card(&self, index: usize) -> Option<Card> {
        self.observe_children()
            .item(index as u32)?
            .downcast::<Card>()
            .ok()
    }

    pub fn remove_card(&self, card: &Card) {
        card.unparent();
    }

    pub fn origin(&self) -> usize {
        self.imp().origin.get()
    }
}
