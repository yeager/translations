/* gtd-application.c
 *
 * Copyright (C) 2015-2020 Georges Basile Stavracas Neto <georges.stavracas@gmail.com>
 * Copyright (C) 2022-2025 Jamie Murphy <hello@itsjamie.dev>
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
 * along with this program.  If not, see <http://www.gnu.org/licenses/>.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#define G_LOG_DOMAIN "GtdApplication"

#include "config.h"

#include "gtd-application.h"
#include "gtd-debug.h"
#include "gtd-log.h"
#include "gtd-manager.h"
#include "gtd-window.h"

#include <glib.h>
#include <glib-object.h>
#include <gio/gio.h>
#include <glib/gi18n.h>
#include <libedataserver/libedataserver.h>

struct _GtdApplication
{
  AdwApplication         parent;

  GtkWidget             *window;
};

static void           gtd_application_show_about                  (GSimpleAction        *simple,
                                                                   GVariant             *parameter,
                                                                   gpointer              user_data);

static void           gtd_application_quit                        (GSimpleAction        *simple,
                                                                   GVariant             *parameter,
                                                                   gpointer              user_data);

static void           gtd_application_show_help                   (GSimpleAction        *simple,
                                                                   GVariant             *parameter,
                                                                   gpointer              user_data);

G_DEFINE_TYPE (GtdApplication, gtd_application, ADW_TYPE_APPLICATION)

static gboolean show_version = FALSE;

static GOptionEntry cmd_options[] = {
  /* FIXME: This is only really useful if Endeavour is ran as a service. Is that desired functionality? */
  { "quit", 'q', 0,G_OPTION_ARG_NONE, NULL, N_("Quit Endeavour"), NULL },
  { "debug", 'd', 0, G_OPTION_ARG_NONE, NULL, N_("Enable debug messages"), NULL },
  { "version", 'v', 0, G_OPTION_ARG_NONE, &show_version, N_("Print version information"), NULL },
  { NULL }
};

static const GActionEntry gtd_application_entries[] = {
  { "about",  gtd_application_show_about },
  { "quit",   gtd_application_quit },
  { "help",   gtd_application_show_help }
};

static gchar*
build_about_copyright (void)
{
  g_autoptr (GDateTime) dt = NULL;

  dt = g_date_time_new_now_local ();

  return g_strdup_printf(_("Copyright \xC2\xA9 2015\xE2\x80\x93%d The Endeavour authors"),
                         g_date_time_get_year (dt));
}

static gchar*
build_about_sysinfo (void)
{
  GString *str = g_string_new (NULL);

  g_string_append_printf (str, "Endeavour ('%s')\n\n", PACKAGE_VERSION);

  /* Check Flatpak */
  if (g_file_test ("/.flatpak-info", G_FILE_TEST_EXISTS))
    g_string_append (str, "* Flatpak: yes\n");

  /* Get Gtk/Adwaita Library Versions */
  g_string_append_printf (str,
                          "* GLib: %d.%d.%d (%d.%d.%d)\n",
                          glib_major_version,
                          glib_minor_version,
                          glib_micro_version,
                          GLIB_MAJOR_VERSION,
                          GLIB_MINOR_VERSION,
                          GLIB_MICRO_VERSION);
  g_string_append_printf (str,
                          "* GTK: %d.%d.%d (%d.%d.%d)\n",
                          gtk_get_major_version (),
                          gtk_get_minor_version (),
                          gtk_get_micro_version (),
                          GTK_MAJOR_VERSION,
                          GTK_MINOR_VERSION,
                          GTK_MICRO_VERSION);
  g_string_append_printf (str,
                          "* Libadwaita: %d.%d.%d (%d.%d.%d)\n",
                          adw_get_major_version (),
                          adw_get_minor_version (),
                          adw_get_micro_version (),
                          ADW_MAJOR_VERSION,
                          ADW_MINOR_VERSION,
                          ADW_MICRO_VERSION);

  /* Get e-d-s Version */
  g_string_append_printf (str,
                          "* EDS: %d.%d.%d (%d.%d.%d)\n",
                          eds_major_version,
                          eds_minor_version,
                          eds_micro_version,
                          EDS_MAJOR_VERSION,
                          EDS_MINOR_VERSION,
                          EDS_MICRO_VERSION);
  g_string_append_printf (str, "* GdkDisplay: %s", G_OBJECT_TYPE_NAME (gdk_display_get_default ()));

  return g_string_free_and_steal (str);
}

static void
gtd_application_show_about (GSimpleAction *simple,
                            GVariant      *parameter,
                            gpointer       user_data)
{
  GtdApplication *self;
  AdwDialog *about;
  g_autofree gchar *copyright = NULL;
  g_autofree gchar *sysinfo = NULL;

  static const gchar *developers[] = {
    "Emmanuele Bassi <ebassi@gnome.org>",
    "Georges Basile Stavracas Neto <georges.stavracas@gmail.com>",
    "Isaque Galdino <igaldino@gmail.com>",
    "Patrick Griffis <tingping@tingping.se>",
    "Jamie Murphy <jmurphy@gnome.org>",
    "Saiful B. Khan <saifulbkhan@gmail.com>",
    NULL
  };

  static const gchar *designers[] = {
    "Allan Day <allanpday@gmail.com>",
    "Jakub Steiner <jimmac@gmail.com>",
    "Tobias Bernard <tbernard@gnome.org>",
    NULL
  };

  self = GTD_APPLICATION (user_data);

  copyright = build_about_copyright ();
  sysinfo = build_about_sysinfo ();

  about = adw_about_dialog_new_from_appdata ("/org/gnome/todo/appdata", MAJOR_VERSION);

  adw_about_dialog_set_designers (ADW_ABOUT_DIALOG (about), designers);
  adw_about_dialog_set_developers (ADW_ABOUT_DIALOG (about), developers);
  adw_about_dialog_set_debug_info (ADW_ABOUT_DIALOG (about), sysinfo);
  adw_about_dialog_set_copyright (ADW_ABOUT_DIALOG (about), copyright);
  adw_about_dialog_set_debug_info_filename (ADW_ABOUT_DIALOG (about), "Endeavour.txt");
  adw_about_dialog_set_translator_credits (ADW_ABOUT_DIALOG (about), _("translator-credits"));

  adw_about_dialog_set_version (ADW_ABOUT_DIALOG (about), PACKAGE_VERSION);

  adw_dialog_present (about, GTK_WIDGET (self->window));
}

static void
gtd_application_quit (GSimpleAction *simple,
                      GVariant      *parameter,
                      gpointer       user_data)
{
  GtdApplication *self = GTD_APPLICATION (user_data);

  gtk_window_destroy (GTK_WINDOW (self->window));
}

static void
gtd_application_show_help (GSimpleAction *simple,
                           GVariant      *parameter,
                           gpointer       user_data)
{
  GtdApplication *self = GTD_APPLICATION (user_data);
  GtkFileLauncher *file_launcher = gtk_file_launcher_new (g_file_new_for_uri ("help:endeavour"));

  gtk_file_launcher_launch (file_launcher, GTK_WINDOW (self->window), NULL, NULL, NULL);
}

/*
 * GObject overrides
 */

static void
gtd_application_activate (GApplication *application)
{
  GtdApplication *self;

  GTD_ENTRY;

  self = GTD_APPLICATION (application);

  if (!self->window) {
    self->window = gtd_window_new (self);

    g_object_add_weak_pointer (G_OBJECT (self->window), (gpointer*) &self->window);
  }

  gtk_window_present (GTK_WINDOW (self->window));

  GTD_EXIT;
}

static void
set_accel_for_action (GtdApplication *self,
                      const gchar    *detailed_action_name,
                      const gchar    *accel)
{
  const char *accels[] = { accel, NULL };

  gtk_application_set_accels_for_action (GTK_APPLICATION (self), detailed_action_name, accels);
}

static void
gtd_application_startup (GApplication *application)
{
  GtdApplication *self;

  GTD_ENTRY;

  self = GTD_APPLICATION (application);

  gtk_window_set_default_icon_name (APPLICATION_ID);

  /* add actions */
  g_action_map_add_action_entries (G_ACTION_MAP (self),
                                   gtd_application_entries,
                                   G_N_ELEMENTS (gtd_application_entries),
                                   self);

  G_APPLICATION_CLASS (gtd_application_parent_class)->startup (application);

  set_accel_for_action (self, "app.quit", "<Control>Q");
  set_accel_for_action (self, "app.help", "F1");

  GTD_EXIT;
}

static gint
gtd_application_handle_local_options (GApplication *app,
                                      GVariantDict *options)
{
  /* Initialize logging */
  if (g_variant_dict_contains (options, "debug"))
    gtd_log_init ();
  
  if (show_version) {
    g_print ("endeavour: Version %s\n", PACKAGE_VERSION);
    return 0;
  }

  return -1;
}

static void
gtd_application_class_init (GtdApplicationClass *klass)
{
  GApplicationClass *application_class = G_APPLICATION_CLASS (klass);

  application_class->activate = gtd_application_activate;
  application_class->startup = gtd_application_startup;
  application_class->handle_local_options = gtd_application_handle_local_options;
}

static void
gtd_application_init (GtdApplication *self)
{
  g_application_add_main_option_entries (G_APPLICATION (self), cmd_options);
}

/* Public API */
GtdApplication *
gtd_application_new (void)
{
  return g_object_new (GTD_TYPE_APPLICATION,
                       "application-id", APPLICATION_ID,
                       "flags", G_APPLICATION_DEFAULT_FLAGS,
                       "resource-base-path", "/org/gnome/todo",
                       NULL);
}
