/* renderer.rs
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

use crate::{card::Card, games};
use gtk::gdk::*;
use gtk::prelude::*;

thread_local! {
    pub static TEXTURES: std::cell::RefCell<Vec<MemoryTexture>> = std::cell::RefCell::new(Vec::new());
    pub static ASPECT:std::cell::Cell<f32> = std::cell::Cell::new(0.0);
    pub static ACTIVE_THEME:std::cell::RefCell<String> = std::cell::RefCell::new(String::new());
}

/* If this is updated, update the theme indexes in preferences_dialog.rs */
pub const THEME_NAMES: [&str; 27] = [
    "adler",
    "anglo",
    "anglo_poker",
    "atlasnye",
    "atlasnye_cyrillic",
    "atlasnye_skat",
    "clubkarte",
    "l-&-h",
    "minimum",
    "minimum_dark",
    "mittelalter",
    "napoli",
    "napoli_4_color",
    "neoclassical",
    "neoclassical_4_color",
    "ornamental",
    "paris",
    "pixelangelo",
    "pixelangelo_compact",
    "plastic",
    "simplistic",
    "swiss-XVII",
    "tango_nuevo",
    "tarot",
    "tigullio",
    "tragy",
    "XSkat",
];

pub fn requested_theme() -> String {
    use gtk::prelude::*;
    let settings = gio::Settings::new(crate::APP_ID);
    let mut theme_name = settings.string("theme").to_string();
    let is_dark = adw::StyleManager::default().is_dark();

    if theme_name == "minimum" && is_dark {
        theme_name = "minimum_dark".to_string();
    } else if theme_name == "minimum_dark" && !is_dark {
        theme_name = "minimum".to_string();
    }

    theme_name
}

pub fn monitors() -> gio::ListModel {
    let window = crate::window::SolitaireWindow::get_window().unwrap();
    RootExt::display(&window).monitors()
}

pub fn create_theme_preview(theme: &str) -> adw::WrapBox {
    let preview = adw::WrapBox::new();
    preview.set_justify(adw::JustifyMode::Fill);
    preview.set_justify_last_line(true);
    preview.set_child_spacing(6);
    preview.set_line_spacing(6);
    preview.add_css_class("card");
    preview.add_css_class("padding");

    let mut card_theme = theme_for_name(theme);
    adjust_theme(&mut card_theme, monitors());
    let renderer = rsvg::CairoRenderer::new(&card_theme.handle);
    for i in 0..5 {
        let id = glib::random_int_range(0, 52);
        let card = Card::new_without_controllers(id, card_texture(id, &renderer, &card_theme));
        card.set_height_request(100);
        card.set_width_request(70);
        preview.append(&card);
        if i == 4 {
            if TEXTURES.with_borrow(|t| t.is_empty()) {
                TEXTURES
                    .with_borrow_mut(|t| t.push(draw_card("back", &renderer, &card_theme, 2, 4)));
            }
            card.flip();
        }
    }
    preview
}

pub fn set_preview_theme(preview: &adw::WrapBox, name: &str) {
    let mut card_theme = theme_for_name(name);
    adjust_theme(&mut card_theme, monitors());
    let renderer = rsvg::CairoRenderer::new(&card_theme.handle);
    let back_texture = draw_card("back", &renderer, &card_theme, 2, 4);

    let mut next_card = preview.first_child().and_downcast::<Card>();
    while let Some(card) = next_card {
        use adw::prelude::*;
        let texture = card_texture(card.card_id() as i32, &renderer, &card_theme);
        let picture = card
            .first_child()
            .unwrap()
            .downcast::<gtk::Picture>()
            .unwrap();

        if card.is_face_up() {
            picture.set_paintable(Some(&texture));
        } else {
            picture.set_paintable(Some(&back_texture));
        }

        if let Some(widget) = card.next_sibling() {
            next_card = Some(widget.downcast::<Card>().unwrap());
        } else {
            next_card = None;
        }
    }
}

pub struct CardTheme {
    pub handle: rsvg::SvgHandle,
    card_width: i32,
    card_height: i32,
    theme_width: f64,
    theme_height: f64,
}

fn draw_card(
    name: &str,
    renderer: &rsvg::CairoRenderer,
    card_theme: &CardTheme,
    card_x: i32,
    card_y: i32,
) -> MemoryTexture {
    let surface = cairo::ImageSurface::create(
        cairo::Format::ARgb32,
        card_theme.card_width,
        card_theme.card_height,
    )
    .expect("Couldn't create surface");

    let cr = cairo::Context::new(&surface).expect("Couldn't create cairo context");
    // Render a single SVG layer, marked by a <g>
    renderer
        .render_layer(
            &cr,
            Some(&format!("#{name}")),
            &cairo::Rectangle::new(
                (-card_theme.card_width * card_x) as f64,
                (-card_theme.card_height * card_y) as f64,
                card_theme.theme_width,
                card_theme.theme_height,
            ),
        )
        .expect(&format!("Failed to render layer {name}"));

    drop(cr);
    let stride = surface.stride() as usize;
    let data = surface
        .take_data()
        .expect("Failed to get data from surface");
    // Create a texture from the surface
    let bytes = glib::Bytes::from(&data[..]);
    MemoryTexture::new(
        card_theme.card_width,
        card_theme.card_height,
        MemoryFormat::B8g8r8a8Premultiplied, // Match ARGB32 surface
        &bytes,
        stride,
    )
}

pub fn theme_for_name(theme_name: &str) -> CardTheme {
    macro_rules! theme_sizes {
        ($card_width:expr, $card_height:expr) => {{
            const THEME_WIDTH: i32 = $card_width * 13;
            const THEME_HEIGHT: i32 = $card_height * 5;
            ($card_width, $card_height, THEME_WIDTH, THEME_HEIGHT)
        }};
    }

    let (card_width, card_height, theme_width, theme_height) = match theme_name {
        // use theme_sizes!(`card width`, `card height`)
        "adler" => theme_sizes!(2, 3),
        "anglo" => theme_sizes!(9, 14),
        "anglo_poker" => theme_sizes!(241, 337),
        "atlasnye" => theme_sizes!(2, 3),
        "atlasnye_cyrillic" => theme_sizes!(2, 3),
        "atlasnye_skat" => theme_sizes!(2, 3),
        "clubkarte" => theme_sizes!(2, 3),
        "l-&-h" => theme_sizes!(2, 3),
        "minimum" => theme_sizes!(5, 7),
        "minimum_dark" => theme_sizes!(5, 7),
        "mittelalter" => theme_sizes!(2, 3),
        "napoli" => theme_sizes!(9, 14),
        "napoli_4_color" => theme_sizes!(9, 14),
        "neoclassical" => theme_sizes!(145, 216),
        "neoclassical_4_color" => theme_sizes!(145, 216),
        "ornamental" => theme_sizes!(139, 189),
        "paris" => theme_sizes!(178, 251),
        "pixelangelo" => theme_sizes!(73, 109),
        "pixelangelo_compact" => theme_sizes!(25, 37),
        "plastic" => theme_sizes!(101, 141),
        "simplistic" => theme_sizes!(217, 337),
        "swiss-XVII" => theme_sizes!(79, 123),
        "tango_nuevo" => theme_sizes!(71, 96),
        "tarot" => theme_sizes!(4, 7),
        "tigullio" => theme_sizes!(39, 59),
        "tragy" => theme_sizes!(2, 3),
        "XSkat" => theme_sizes!(291, 451),
        _ => panic!("Unknown card theme: {}", theme_name),
    };

    let resource = gio::resources_lookup_data(
        &*format!("/org/gnome/gitlab/wwarner/Solitaire/card_themes/{theme_name}.svg"),
        gio::ResourceLookupFlags::NONE,
    )
    .expect("Failed to load resource data");
    let handle = rsvg::Loader::new()
        .read_stream(
            &gio::MemoryInputStream::from_bytes(&resource),
            None::<&gio::File>,
            None::<&gio::Cancellable>,
        )
        .expect("Failed to load SVG");
    CardTheme {
        handle,
        card_width,
        card_height,
        theme_width: theme_width as f64,
        theme_height: theme_height as f64,
    }
}

pub fn card_texture(
    id: i32,
    renderer: &rsvg::CairoRenderer,
    card_theme: &CardTheme,
) -> MemoryTexture {
    let x = id % 13;
    let y = id / 13;
    let card_name = format!("{}_{}", games::SUITES[y as usize], games::RANKS[x as usize]);
    draw_card(&card_name, &renderer, &card_theme, x, y)
}

pub fn adjust_theme(card_theme: &mut CardTheme, monitors: gio::ListModel) {
    let mut largest_scale = 1;
    for i in 0..monitors.n_items() {
        let monitor = monitors.item(i).unwrap().downcast::<Monitor>().unwrap();
        let scale = monitor.scale();
        let geometry = monitor.geometry();
        let width = geometry.width() as f64 / scale;
        let height = geometry.height() as f64 / scale;
        let width_scale = width / (card_theme.card_width * 2) as f64;
        let height_scale = height / (card_theme.card_height * 2) as f64;

        fn set_if_greater(a: &mut i32, b: i32) {
            if *a < b {
                *a = b
            }
        }
        if width_scale < height_scale {
            // Width constrained
            set_if_greater(&mut largest_scale, width_scale as i32);
        } else {
            // Height constrained
            set_if_greater(&mut largest_scale, height_scale as i32);
        }
    }

    card_theme.card_height = card_theme.card_height * largest_scale;
    card_theme.card_width = card_theme.card_width * largest_scale;
    let largest_scale_f = largest_scale as f64;
    card_theme.theme_width = card_theme.theme_width * largest_scale_f;
    card_theme.theme_height = card_theme.theme_height * largest_scale_f;
}

pub fn adjust_theme_for_size(card_theme: &mut CardTheme, width: i32, height: i32) {
    let mut largest_scale = 1;
    let width_scale = width as f64 / (card_theme.card_width * 2) as f64;
    let height_scale = height as f64 / (card_theme.card_height * 2) as f64;

    fn set_if_greater(a: &mut i32, b: i32) {
        if *a < b {
            *a = b
        }
    }
    if width_scale < height_scale {
        // Width constrained
        set_if_greater(&mut largest_scale, width_scale as i32);
    } else {
        // Height constrained
        set_if_greater(&mut largest_scale, height_scale as i32);
    }

    card_theme.card_height = card_theme.card_height * largest_scale;
    card_theme.card_width = card_theme.card_width * largest_scale;
    let largest_scale_f = largest_scale as f64;
    card_theme.theme_width = card_theme.theme_width * largest_scale_f;
    card_theme.theme_height = card_theme.theme_height * largest_scale_f;
}

pub fn load_card_textures(monitors: gio::ListModel, mut card_theme: CardTheme) {
    adjust_theme(&mut card_theme, monitors);

    ASPECT.set(card_theme.card_height as f32 / card_theme.card_width as f32);
    let renderer = rsvg::CairoRenderer::new(&card_theme.handle);
    TEXTURES.with_borrow_mut(|textures| {
        textures.clear();
        for id in 0..52 {
            textures.push(card_texture(id, &renderer, &card_theme));
        }
        textures.push(draw_card("back", &renderer, &card_theme, 2, 4));
    });
}

pub fn create_cards(cards: &mut Vec<Card>) {
    TEXTURES.with_borrow(|textures| {
        for id in 0..52 {
            cards.push(Card::new(id as i32, textures[id].clone()));
        }
    });
}
