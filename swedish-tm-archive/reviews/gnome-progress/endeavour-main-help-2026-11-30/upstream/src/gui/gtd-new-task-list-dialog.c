/* gtd-new-task-list-dialog.c
 *
 * Copyright (C) 2025 Jamie Murphy <jmurphy@gnome.org>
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
 */

#define G_LOG_DOMAIN "GtdNewTaskListDialog"

#include "config.h"

#include "gtd-debug.h"
#include "gtd-new-task-list-dialog.h"
#include "gtd-manager.h"
#include "gtd-utils.h"

#include <glib/gi18n.h>

struct _GtdNewTaskListDialog
{
  AdwDialog    parent;

  AdwEntryRow *task_list_name_row;
  GtkButton   *create_list_button;

  GtdProvider *provider;
};

G_DEFINE_TYPE (GtdNewTaskListDialog, gtd_new_task_list_dialog, ADW_TYPE_DIALOG);

enum
{
  PROP_0,
  PROP_PROVIDER,
  LAST_PROP
};

static GParamSpec *properties[LAST_PROP] = { NULL, };

/*
 * Auxilary methods
 */

static void
on_task_list_created_cb (GObject      *source,
                         GAsyncResult *result,
                         gpointer      user_data)
{
  g_autoptr (GError) error = NULL;

  gtd_provider_create_task_list_finish (GTD_PROVIDER (source), result, &error);

  if (error)
    {
      g_warning ("Error creating task list: %s", error->message);

      gtd_manager_emit_error_message (gtd_manager_get_default (),
                                      _("An error occurred while creating a task list"),
                                      error->message,
                                      NULL,
                                      NULL);
    }
}

static void
create_task_list (GtdNewTaskListDialog *self)
{
  GtdProvider *provider;
  const gchar *name;

  provider = self->provider;
  name = gtk_editable_get_text (GTK_EDITABLE (self->task_list_name_row));

  gtd_provider_create_task_list (provider,
                                 name,
                                 NULL,
                                 on_task_list_created_cb,
                                 self);
}

static bool
on_web_description_label_link_activated_cb (GtkLabel             *label,
                                            gchar                *uri,
                                            GtdNewTaskListDialog *self)
{
  GDBusConnection *connection = g_application_get_dbus_connection (g_application_get_default ());

  gtd_launch_gnome_settings (connection, "online-accounts", NULL);

  return true;
}

static void
on_task_list_name_row_changed_cb (GtdNewTaskListDialog *self,
                                  GParamSpec           *spec,
                                  AdwEntryRow          *entry)
{
  g_return_if_fail (GTD_IS_NEW_TASK_LIST_DIALOG (self));
  g_return_if_fail (ADW_IS_ENTRY_ROW (entry));

  gtk_widget_set_sensitive (GTK_WIDGET (self->create_list_button), adw_entry_row_get_text_length (entry) > 0);
}

static void
on_create_list_button_clicked_cb (GtdNewTaskListDialog *self,
                                  GtkButton            *btn)
{
  g_return_if_fail (GTD_IS_NEW_TASK_LIST_DIALOG (self));

  create_task_list (self);
  adw_dialog_close (ADW_DIALOG (self));
}

/*
 * GObject overrides
 */

static void
gtd_new_task_list_dialog_finalize (GObject *object)
{
  GtdNewTaskListDialog *self = GTD_NEW_TASK_LIST_DIALOG (object);

  g_clear_object (&self->provider);

  G_OBJECT_CLASS (gtd_new_task_list_dialog_parent_class)->finalize (object);
}

static void
gtd_new_task_list_dialog_get_property (GObject    *object,
                                       guint       prop_id,
                                       GValue     *value,
                                       GParamSpec *pspec)
{
  GtdNewTaskListDialog *self = GTD_NEW_TASK_LIST_DIALOG (object);

  switch (prop_id)
    {
    case PROP_PROVIDER:
      g_value_set_object (value, self->provider);
      break;
    
    default:
      G_OBJECT_WARN_INVALID_PROPERTY_ID (object, prop_id, pspec);
    }
}

static void
gtd_new_task_list_dialog_set_property (GObject      *object,
                                       guint         prop_id,
                                       const GValue *value,
                                       GParamSpec   *pspec)
{
  GtdNewTaskListDialog *self = GTD_NEW_TASK_LIST_DIALOG (object);

  switch (prop_id)
    {
    case PROP_PROVIDER:
      self->provider = g_value_get_object (value);

      if (!self->provider)
        break;

      g_object_ref (self->provider);
      break;
    
    default:
      G_OBJECT_WARN_INVALID_PROPERTY_ID (object, prop_id, pspec);
    }
}

static void
gtd_new_task_list_dialog_class_init (GtdNewTaskListDialogClass *klass)
{
  GObjectClass *object_class = G_OBJECT_CLASS (klass);
  GtkWidgetClass *widget_class = GTK_WIDGET_CLASS (klass);

  object_class->finalize = gtd_new_task_list_dialog_finalize;
  object_class->get_property = gtd_new_task_list_dialog_get_property;
  object_class->set_property = gtd_new_task_list_dialog_set_property;

  /**
   * GtdNewTaskListDialog::provider:
   *
   * #GtdProvider related to this dialog.
   */
  properties[PROP_PROVIDER] = g_param_spec_object ("provider",
                                                   "Provider of the dialog",
                                                   "The provider that this dialog holds",
                                                   GTD_TYPE_PROVIDER,
                                                   G_PARAM_READWRITE | G_PARAM_CONSTRUCT_ONLY);

  g_object_class_install_properties (object_class, LAST_PROP, properties);

  gtk_widget_class_set_template_from_resource (widget_class, "/org/gnome/todo/ui/gtd-new-task-list-dialog.ui");

  gtk_widget_class_bind_template_child (widget_class, GtdNewTaskListDialog, task_list_name_row);
  gtk_widget_class_bind_template_child (widget_class, GtdNewTaskListDialog, create_list_button);
  
  gtk_widget_class_bind_template_callback (widget_class, on_task_list_name_row_changed_cb);
  gtk_widget_class_bind_template_callback (widget_class, on_web_description_label_link_activated_cb);
  gtk_widget_class_bind_template_callback (widget_class, on_create_list_button_clicked_cb);
}

static void
gtd_new_task_list_dialog_init (GtdNewTaskListDialog *self)
{
  gtk_widget_init_template (GTK_WIDGET (self));
}

/*
 * Public API
 */

GtdNewTaskListDialog *
gtd_new_task_list_dialog_new (GtdProvider *provider)
{
  return g_object_new (GTD_TYPE_NEW_TASK_LIST_DIALOG,
                       "provider", provider,
                       NULL);
}
