/* preferences_dialog.rs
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

use adw::prelude::*;
use adw::subclass::prelude::*;
use glib::subclass;
use gtk::{CompositeTemplate, gio, glib};
use lggs::prelude::*;

mod imp {
    use super::*;

    #[derive(Default, Debug, CompositeTemplate)]
    #[template(resource = "/org/gnome/gitlab/wwarner/Solitaire/preferences-dialog.ui")]
    pub struct SolitairePreferencesDialog {
        #[template_child]
        page: TemplateChild<adw::PreferencesPage>,
        #[template_child]
        banner: TemplateChild<adw::Banner>,
        #[template_child]
        use_solver_row: TemplateChild<adw::SwitchRow>,
        #[template_child]
        do_winnable_warning_row: TemplateChild<adw::SwitchRow>,
        #[template_child]
        scoring_row: TemplateChild<adw::ComboRow>,
        #[template_child]
        use_seed_row: TemplateChild<adw::SwitchRow>,
        #[template_child]
        seed_row: TemplateChild<adw::EntryRow>,
    }

    #[glib::object_subclass]
    impl ObjectSubclass for SolitairePreferencesDialog {
        const NAME: &'static str = "SolitairePreferencesDialog";
        type ParentType = adw::PreferencesDialog;
        type Type = super::SolitairePreferencesDialog;

        fn class_init(klass: &mut Self::Class) {
            klass.bind_template();
            klass.bind_template_instance_callbacks();
        }

        fn instance_init(obj: &subclass::InitializingObject<Self>) {
            obj.init_template();
        }
    }

    impl ObjectImpl for SolitairePreferencesDialog {
        fn constructed(&self) {
            self.parent_constructed();

            let settings = gio::Settings::new(crate::APP_ID);
            let solver = settings.boolean("solver");
            self.use_solver_row.set_active(solver);
            self.use_solver_row.connect_active_notify(glib::clone!(
                #[weak(rename_to=this)]
                self,
                move |row| {
                    let active = row.is_active();
                    gio::Settings::new(crate::APP_ID)
                        .set("solver", &active)
                        .unwrap_or_else(|e| {
                            glib::g_warning!("solitaire", "Failed to set use solver: {e}")
                        });
                    this.do_winnable_warning_row.set_sensitive(active);
                }
            ));

            self.do_winnable_warning_row
                .set_active(settings.boolean("unwinnable-warning"));
            self.do_winnable_warning_row.set_sensitive(solver);
            self.do_winnable_warning_row
                .connect_active_notify(move |row| {
                    gio::Settings::new(crate::APP_ID)
                        .set("unwinnable-warning", &row.is_active())
                        .unwrap_or_else(|e| {
                            glib::g_warning!(
                                "solitaire",
                                "Failed to set do unwinnable warning: {e}"
                            )
                        });
                });

            let scoring_options = ["time", "moves"];
            let active_scoring_option = &settings.string("score-method");
            self.scoring_row.set_selected(
                scoring_options
                    .iter()
                    .position(|x| x == active_scoring_option)
                    .unwrap() as u32,
            );
            self.scoring_row.connect_selected_notify(glib::clone!(
                #[weak(rename_to=this)]
                self,
                move |row| {
                    gio::Settings::new(crate::APP_ID)
                        .set_string("score-method", scoring_options[row.selected() as usize])
                        .unwrap_or_else(|e| {
                            glib::g_warning!("solitaire", "Failed to set scoring method: {e}")
                        });
                    this.banner.set_revealed(true);
                }
            ));

            let use_seed = settings.boolean("use-seed");
            self.use_seed_row.set_active(use_seed);
            self.use_seed_row.connect_active_notify(glib::clone!(
                #[weak(rename_to=this)]
                self,
                move |row| {
                    let active = row.is_active();
                    gio::Settings::new(crate::APP_ID)
                        .set("use-seed", &active)
                        .unwrap_or_else(|e| {
                            glib::g_warning!("solitaire", "Failed to set use seed: {e}")
                        });
                    this.seed_row.set_sensitive(active);
                }
            ));

            self.seed_row.set_text(&settings.uint("seed").to_string());
            self.seed_row.set_sensitive(use_seed);
            self.seed_row.connect_changed(move |row| {
                gio::Settings::new(crate::APP_ID)
                    .set(
                        "seed",
                        row.text().parse::<u32>().unwrap_or_else(|e| {
                            glib::g_warning!("solitaire", "Failed to parse seed: {e}");
                            return 0;
                        }),
                    )
                    .unwrap_or_else(|e| glib::g_warning!("solitaire", "Failed to set seed: {e}"));
            });

            use crate::{card::Card, renderer};
            let mut theme_names = renderer::THEME_NAMES.to_vec();
            let mut theme_name = settings.string("theme").to_string();

            if adw::StyleManager::default().is_dark() {
                if theme_name == "minimum" {
                    theme_name = "minimum_dark".to_string();
                }
                theme_names.remove(8);
            } else {
                if theme_name == "minimum_dark" {
                    theme_name = "minimum".to_string();
                }
                theme_names.remove(9);
            }

            let appearance_group = lggs::AppearanceGroup::new();
            let thumb_id = (glib::random_int_range(0, 3) * 13) + 12;

            for name in theme_names {
                let mut card_theme = renderer::theme_for_name(name);
                renderer::adjust_theme_for_size(&mut card_theme, 400, 400);
                let renderer = rsvg::CairoRenderer::new(&card_theme.handle);
                let texture = renderer::card_texture(thumb_id, &renderer, &card_theme);
                let card = Card::new_without_controllers(thumb_id, texture);
                card.set_focusable(false);

                appearance_group.add_theme(name, &card);
            }

            appearance_group.set_preview(&theme_name, &renderer::create_theme_preview(&theme_name));
            appearance_group.connect_change_theme(
                move |_, theme_name: &str, widget: &gtk::Widget| {
                    let preview = widget.clone().downcast::<adw::WrapBox>().unwrap();
                    renderer::set_preview_theme(&preview, theme_name);
                    gio::Settings::new(crate::APP_ID)
                        .set("theme", theme_name.to_string())
                        .unwrap_or_else(|e| {
                            glib::g_warning!("solitaire", "Failed to set theme: {e}")
                        });
                    preview.upcast()
                },
            );

            self.obj().connect_closed(move |_dialog| {
                let window = crate::window::SolitaireWindow::get_window().unwrap();
                let theme = renderer::requested_theme();
                window.change_theme(&theme);
            });

            self.page.get().add(&appearance_group);
        }
    }

    impl WidgetImpl for SolitairePreferencesDialog {}

    impl AdwDialogImpl for SolitairePreferencesDialog {}

    impl PreferencesDialogImpl for SolitairePreferencesDialog {}
}

glib::wrapper! {
    pub struct SolitairePreferencesDialog(ObjectSubclass<imp::SolitairePreferencesDialog>)
        @extends gtk::Widget, adw::Dialog, adw::PreferencesDialog,
        @implements gtk::Accessible, gtk::Buildable, gtk::ConstraintTarget;
}

impl Default for SolitairePreferencesDialog {
    fn default() -> Self {
        glib::Object::new()
    }
}

#[gtk::template_callbacks]
impl SolitairePreferencesDialog {
    #[template_callback]
    fn banner_button_clicked(&self) {
        let _ = self.activate_action("app.quit", None);
    }
}
