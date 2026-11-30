/* game_board.rs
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

use gtk::glib;
use gtk::{prelude::*, subclass::prelude::*};
use std::cell::{Cell, RefCell};

glib::wrapper! {
    pub struct AspectGridLayoutChild(ObjectSubclass<imp::AspectGridLayoutChild>)
        @extends gtk::LayoutChild;
}

glib::wrapper! {
    pub struct AspectGridLayout(ObjectSubclass<imp::AspectGridLayout>)
        @extends gtk::LayoutManager;
}

glib::wrapper! {
    pub struct GameBoard(ObjectSubclass<imp::GameBoard>)
        @extends gtk::Widget,
        @implements gtk::Accessible, gtk::Buildable, gtk::ConstraintTarget;
}

mod imp {
    use super::*;

    #[derive(glib::Properties, Default)]
    #[properties(wrapper_type = super::AspectGridLayoutChild)]
    pub struct AspectGridLayoutChild {
        #[property(get, set)]
        column: Cell<f64>,
        #[property(get, set)]
        row: Cell<f64>,
        #[property(get, set)]
        column_span: Cell<f64>,
        #[property(get, set)]
        row_span: Cell<f64>,
    }

    #[glib::object_subclass]
    impl ObjectSubclass for AspectGridLayoutChild {
        const NAME: &'static str = "AspectGridLayoutChild";
        type Type = super::AspectGridLayoutChild;
        type ParentType = gtk::LayoutChild;
    }

    #[glib::derived_properties]
    impl ObjectImpl for AspectGridLayoutChild {}

    impl LayoutChildImpl for AspectGridLayoutChild {}

    #[derive(Default)]
    pub struct AspectGridLayout {
        pub ratio: Cell<f64>,
        pub cols: Cell<f64>,
        pub rows: Cell<f64>,
    }

    #[glib::object_subclass]
    impl ObjectSubclass for AspectGridLayout {
        const NAME: &'static str = "AspectGridLayout";
        type Type = super::AspectGridLayout;
        type ParentType = gtk::LayoutManager;
    }

    impl ObjectImpl for AspectGridLayout {}

    impl LayoutManagerImpl for AspectGridLayout {
        fn allocate(
            &self,
            widget: &gtk::Widget,
            original_width: i32,
            original_height: i32,
            _baseline: i32,
        ) {
            let children = widget.observe_children();
            if children.n_items() == 0 {
                return;
            }
            let col_width1;
            let row_height1;
            let col_width2;
            let row_height2;
            let row_constrained;
            let split;
            let mut h_offset2;
            let mut v_offset2;
            let mut x_spacing1 = 0f64;
            let mut y_spacing1 = 0f64;
            let mut x_spacing_split = 0;
            let mut y_spacing_split = 0;
            {
                let rows = self.rows.get();
                let cols = self.cols.get();
                let width_f = ((original_width as f64) * 0.95).floor();
                let height_f = ((original_height as f64) * 0.95).floor();
                let width = width_f as i32;
                let height = height_f as i32;
                if cols > 1.0 {
                    let width_share = (original_width - width) / 3;
                    let cols_ = cols.ceil() - 1.0;
                    x_spacing1 = (width_share as f64 / cols_).floor();
                    x_spacing_split = width_share % cols_ as i32;
                    h_offset2 = width_share;
                } else {
                    h_offset2 = (original_width - width) / 2;
                }
                if rows > 1.0 {
                    let height_share = (original_height - height) / 3;
                    let rows_ = rows.ceil() - 1.0;
                    y_spacing1 = (height_share as f64 / rows_).floor();
                    y_spacing_split = height_share % rows_ as i32;
                    v_offset2 = height_share;
                } else {
                    v_offset2 = (original_height - height) / 2;
                }
                let ratio_real = height_f / width_f;
                let card_aspect = crate::renderer::ASPECT.get() as f64;
                row_constrained = ratio_real < self.ratio.get() * card_aspect;

                if row_constrained {
                    row_height1 = (height_f / rows).floor();
                    split = height % rows.ceil() as i32;
                    row_height2 = row_height1 + 1.0;
                    col_width1 = (row_height1 / card_aspect).floor();
                    col_width2 = (row_height2 / card_aspect).floor();
                    let unused_x = width_f - (col_width2 * cols);
                    h_offset2 += (unused_x / 2.0) as i32;
                } else {
                    col_width1 = (width_f / cols).floor();
                    col_width2 = col_width1 + 1.0;
                    split = width % cols.ceil() as i32;
                    row_height1 = (col_width1 * card_aspect).floor();
                    row_height2 = (col_width2 * card_aspect).floor();
                    let unused_y = height_f - (row_height2 * rows);
                    v_offset2 += (unused_y / 2.0) as i32;
                }
            }

            let x_spacing2 = x_spacing1 + 1.0;
            let y_spacing2 = y_spacing1 + 1.0;
            let h_offset1 = if row_constrained {
                h_offset2
            } else {
                h_offset2 + split
            };
            let v_offset1 = if row_constrained {
                v_offset2 + split
            } else {
                v_offset2
            };
            let x1 = if row_constrained {
                col_width2
            } else {
                col_width1
            };
            let y1 = if row_constrained {
                row_height1
            } else {
                row_height2
            };

            let mut width;
            let mut height;
            let mut x;
            let mut y;
            let mut h_mod;
            let mut v_mod;

            for i in 0..children.n_items() {
                let child_widget = children.item(i).unwrap().downcast::<gtk::Widget>().unwrap();
                let layout_child = self
                    .obj()
                    .layout_child(&child_widget)
                    .downcast::<super::AspectGridLayoutChild>()
                    .unwrap();
                let n_constrained = if row_constrained {
                    layout_child.row()
                } else {
                    layout_child.column()
                }
                .ceil() as i32;
                if n_constrained < split {
                    h_mod = h_offset2;
                    v_mod = v_offset2;
                    width = col_width2;
                    height = row_height2;
                    x = col_width2;
                    y = row_height2;
                } else {
                    h_mod = h_offset1;
                    v_mod = v_offset1;
                    width = col_width1;
                    height = row_height1;
                    x = x1;
                    y = y1;
                };

                if (layout_child.column() as i32) < x_spacing_split {
                    x += x_spacing2;
                } else {
                    x += x_spacing1;
                    h_mod += x_spacing_split;
                }
                if (layout_child.row() as i32) < y_spacing_split {
                    y += y_spacing2;
                } else {
                    y += y_spacing1;
                    v_mod += y_spacing_split;
                }

                let allocation = gtk::Allocation::new(
                    (layout_child.column() * x) as i32 + h_mod,
                    (layout_child.row() * y) as i32 + v_mod,
                    (layout_child.column_span() * width) as i32,
                    (layout_child.row_span() * height) as i32,
                );

                child_widget.size_allocate(&allocation, -1);
            }
        }

        fn layout_child_type() -> Option<glib::Type> {
            Some(super::AspectGridLayoutChild::static_type())
        }

        fn measure(
            &self,
            _widget: &gtk::Widget,
            orientation: gtk::Orientation,
            for_size: i32,
        ) -> (i32, i32, i32, i32) {
            let card_aspect = crate::renderer::ASPECT.get() as f64;
            let nat_size;
            if for_size == -1 {
                nat_size = 0;
            } else if orientation == gtk::Orientation::Horizontal {
                nat_size = (for_size as f64 / (self.ratio.get() * card_aspect)) as i32;
            } else {
                nat_size = (for_size as f64 * (self.ratio.get() * card_aspect)) as i32;
            }

            (0, nat_size, -1, -1)
        }
    }

    #[derive(Default)]
    pub struct GameBoard {
        pub front: Cell<Option<gtk::Widget>>,
        pub back: RefCell<Vec<gtk::Widget>>,
        pub selected_card: RefCell<Option<crate::card::Card>>,
    }

    #[glib::object_subclass]
    impl ObjectSubclass for GameBoard {
        const NAME: &'static str = "GameBoard";
        type Type = super::GameBoard;
        type ParentType = gtk::Widget;

        fn class_init(klass: &mut Self::Class) {
            klass.set_layout_manager_type::<super::AspectGridLayout>();
        }
    }

    impl ObjectImpl for GameBoard {
        fn dispose(&self) {
            while let Some(child) = self.obj().first_child() {
                child.unparent();
            }
        }
    }

    impl WidgetImpl for GameBoard {
        fn snapshot(&self, snapshot: &gtk::Snapshot) {
            let mut children = self.back.borrow().clone();
            let front = self.front.take();
            let mut maybe_child = self.obj().first_child();
            if let Some(ref front) = front {
                while let Some(ref child) = maybe_child {
                    if !children.contains(&child) && child != front {
                        children.push(child.clone());
                    }
                    maybe_child = child.next_sibling();
                }
            } else {
                while let Some(ref child) = maybe_child {
                    if !children.contains(&child) {
                        children.push(child.clone());
                    }
                    maybe_child = child.next_sibling();
                }
            }
            let obj = self.obj();
            for child in children.iter() {
                obj.snapshot_child(child, snapshot);
            }
            if let Some(ref front) = front {
                obj.snapshot_child(front, snapshot);
            }
            self.front.set(front);
        }
    }
}

impl GameBoard {
    pub fn new() -> Self {
        glib::Object::new()
    }

    pub fn add(
        &self,
        widget: &impl IsA<gtk::Widget>,
        column: i32,
        row: i32,
        width: i32,
        height: i32,
    ) {
        if widget.parent().is_some() {
            return;
        }
        widget.set_parent(&self.clone().upcast::<gtk::Widget>());
        let layout_child = self
            .layout_manager()
            .unwrap()
            .layout_child(widget)
            .downcast::<AspectGridLayoutChild>()
            .unwrap();
        layout_child.set_column(column as f64);
        layout_child.set_row(row as f64);
        layout_child.set_column_span(width as f64);
        layout_child.set_row_span(height as f64);
        self.recalculate_layout(widget);
    }

    pub fn add_float(
        &self,
        widget: &impl IsA<gtk::Widget>,
        column: f64,
        row: f64,
        width: f64,
        height: f64,
    ) {
        widget.set_parent(&self.clone().upcast::<gtk::Widget>());
        let layout_child = self
            .layout_manager()
            .unwrap()
            .layout_child(widget)
            .downcast::<AspectGridLayoutChild>()
            .unwrap();
        layout_child.set_column(column);
        layout_child.set_row(row);
        layout_child.set_column_span(width);
        layout_child.set_row_span(height);
        self.recalculate_layout(widget);
    }

    pub fn recalculate_layout(&self, new_widget: &impl IsA<gtk::Widget>) {
        fn set_if_greater(lesser: &Cell<f64>, greater: f64) -> bool {
            let set = lesser.get() < greater;
            if set {
                lesser.set(greater);
            }
            set
        }

        let layout = self
            .layout_manager()
            .unwrap()
            .downcast::<AspectGridLayout>()
            .unwrap();
        let imp = layout.imp();
        let layout_child = layout
            .layout_child(new_widget)
            .downcast::<AspectGridLayoutChild>()
            .unwrap();
        if set_if_greater(&imp.rows, layout_child.row() + layout_child.row_span())
            || set_if_greater(
                &imp.cols,
                layout_child.column() + layout_child.column_span(),
            )
        {
            imp.ratio.set(imp.rows.get() / imp.cols.get());
        }
    }

    pub fn reset_layout(&self) {
        let layout = self
            .layout_manager()
            .unwrap()
            .downcast::<AspectGridLayout>()
            .unwrap();
        let imp = layout.imp();
        imp.cols.set(0.0);
        imp.rows.set(0.0);
        imp.ratio.set(0.0);
    }

    pub fn send_to_back(&self, widget: &impl IsA<gtk::Widget>) {
        let imp = self.imp();
        imp.back.borrow_mut().push(widget.clone().into());
    }

    pub fn reset_position(&self, widget: &impl IsA<gtk::Widget>) {
        let imp = self.imp();
        let pos = imp.back.borrow().iter().position(|x| x == widget);
        if let Some(pos) = pos {
            imp.back.borrow_mut().remove(pos);
        }
    }

    #[inline]
    pub fn reset_positions(&self) {
        self.imp().back.borrow_mut().clear();
    }

    pub fn selected_card(&self) -> Option<crate::card::Card> {
        self.imp().selected_card.borrow().clone()
    }

    pub fn set_front_child(&self, child: Option<&impl IsA<gtk::Widget>>) {
        if let Some(some_child) = child {
            self.imp().front.set(Some(some_child.clone().into()));
        } else {
            self.imp().front.set(None);
        }
    }
}
