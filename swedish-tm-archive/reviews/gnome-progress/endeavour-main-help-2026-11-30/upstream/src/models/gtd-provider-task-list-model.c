/* gtd-provider-task-list-model.c
 *
 * Copyright 2025 Jamie Murphy <hello@itsjamie.dev>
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

#define G_LOG_DOMAIN "GtdProviderTaskListModel"

#include "gtd-debug.h"
#include "gtd-provider-task-list-model.h"
#include "gtd-task-list.h"
#include "gtd-utils.h"

struct _GtdProviderTaskListModel
{
  GObject      parent;

  GtdProvider *provider;
  GList       *sorted_task_lists;

  gboolean     archived;
  guint        n_items;
};

static void             g_list_model_iface_init             (GListModelInterface *iface);

G_DEFINE_TYPE_WITH_CODE (GtdProviderTaskListModel, gtd_provider_task_list_model, G_TYPE_OBJECT,
                         G_IMPLEMENT_INTERFACE (G_TYPE_LIST_MODEL, g_list_model_iface_init))

enum
{
  PROP_0,
  PROP_PROVIDER,
  PROP_ARCHIVED,
  PROP_N_ITEMS,
  N_PROPS
};

static GParamSpec *properties [N_PROPS];

/*
 * Callbacks
 */

static gint
compare_lists_cb (GtdTaskList *list_a,
                  GtdTaskList *list_b)
{
  return gtd_collate_compare_strings (gtd_task_list_get_name (list_a), gtd_task_list_get_name (list_b));
}

static void
on_list_added_cb (GtdProviderTaskListModel *self,
                  GtdTaskList              *list)
{
  gint position;

  position = g_list_index (self->sorted_task_lists, list);
  if (position != -1)
    g_assert_not_reached ();

  if (self->archived != gtd_task_list_get_archived (list))
    return;
  
  if (gtd_task_list_is_inbox (list))
    return;

  self->sorted_task_lists = g_list_insert_sorted (self->sorted_task_lists,
                                                  g_object_ref (list),
                                                  (GCompareFunc) compare_lists_cb);

  position = g_list_index (self->sorted_task_lists, list);

  GTD_TRACE_MSG ("Inserted new list with position=%u", position);

  self->n_items++;
  g_object_notify (G_OBJECT (self), "n-items");
  g_list_model_items_changed (G_LIST_MODEL (self), position, 0, 1);
}

static void
on_list_removed_cb (GtdProviderTaskListModel *self,
                    GtdTaskList              *list)
{
  gint position;

  position = g_list_index (self->sorted_task_lists, list);

  /*
   * Make sure we're not changing the model if the task list isn't present already
   */
  if (position == -1)
    return;

  self->sorted_task_lists = g_list_remove (self->sorted_task_lists,
                                           g_object_ref (list));

  GTD_TRACE_MSG ("Removed list with position=%u", position);

  self->n_items--;
  g_object_notify (G_OBJECT (self), "n-items");
  g_list_model_items_changed (G_LIST_MODEL (self), position, 1, 0);
}

static void
on_list_changed_cb (GtdProviderTaskListModel *self,
                    GtdTaskList              *list)
{
  gboolean archived;

  archived = gtd_task_list_get_archived (list);

  /*
   * The task was either archived or unarchived;
   * change it's status in relation to this current model
   */
  if (archived == self->archived)
    on_list_added_cb (self, list);
  else
    on_list_removed_cb (self, list);
}

/*
 * GListModel iface
 */

static gpointer
gtd_provider_task_list_model_get_item (GListModel *model,
                                       guint       position)
{
  GtdProviderTaskListModel *self = GTD_PROVIDER_TASK_LIST_MODEL (model);

  return g_list_nth_data (self->sorted_task_lists, position);
}

static guint
gtd_provider_task_list_model_get_n_items (GListModel *model)
{
  GtdProviderTaskListModel *self = GTD_PROVIDER_TASK_LIST_MODEL (model);

  /*
   * Instead of iterating the entire list, let's provide the item count as a single integer that is changed whenever our internal list is changed.
   */
  return self->n_items;
}

static GType
gtd_provider_task_list_model_get_item_type (GListModel *model)
{
  return GTD_TYPE_TASK_LIST;
}

static void
g_list_model_iface_init (GListModelInterface *iface)
{
  iface->get_item = gtd_provider_task_list_model_get_item;
  iface->get_n_items = gtd_provider_task_list_model_get_n_items;
  iface->get_item_type = gtd_provider_task_list_model_get_item_type;
}

/*
 * GObject overrides
 */

static void
gtd_provider_task_list_model_finalize (GObject *object)
{
  GtdProviderTaskListModel *self = GTD_PROVIDER_TASK_LIST_MODEL (object);

  g_clear_object (&self->provider);
  g_clear_object (&self->sorted_task_lists);

  G_OBJECT_CLASS (gtd_provider_task_list_model_parent_class)->finalize (object);
}

static void
gtd_provider_task_list_model_constructed (GObject *object)
{
  GtdProviderTaskListModel *self = GTD_PROVIDER_TASK_LIST_MODEL (object);
  g_autoptr(GList) task_lists = NULL;

  g_assert (self->provider != NULL);

  task_lists = gtd_provider_get_task_lists (self->provider);
  self->sorted_task_lists = g_list_sort (task_lists, (GCompareFunc) compare_lists_cb);

  self->n_items = g_list_length (self->sorted_task_lists);

  g_signal_connect_swapped (self->provider, "list-added", G_CALLBACK (on_list_added_cb), self);
  g_signal_connect_swapped (self->provider, "list-changed", G_CALLBACK (on_list_changed_cb), self);
  g_signal_connect_swapped (self->provider, "list-removed", G_CALLBACK (on_list_removed_cb), self);

  G_OBJECT_CLASS (gtd_provider_task_list_model_parent_class)->constructed (object);
}

static void
gtd_provider_task_list_model_get_property (GObject    *object,
                                           guint       prop_id,
                                           GValue     *value,
                                           GParamSpec *pspec)
{
  GtdProviderTaskListModel *self = GTD_PROVIDER_TASK_LIST_MODEL (object);

  switch (prop_id)
    {
    case PROP_PROVIDER:
      g_value_set_object (value, self->provider);
      break;

    case PROP_ARCHIVED:
      g_value_set_boolean (value, self->archived);
      break;
    
    case PROP_N_ITEMS:
      g_value_set_uint (value, gtd_provider_task_list_model_get_n_items (G_LIST_MODEL (self)));
      break;

    default:
      G_OBJECT_WARN_INVALID_PROPERTY_ID (object, prop_id, pspec);
    }
}

static void
gtd_provider_task_list_model_set_property (GObject      *object,
                                           guint         prop_id,
                                           const GValue *value,
                                           GParamSpec   *pspec)
{
  GtdProviderTaskListModel *self = GTD_PROVIDER_TASK_LIST_MODEL (object);

  switch (prop_id)
    {
    case PROP_PROVIDER:
      g_assert(self->provider == NULL);
      self->provider = g_value_dup_object (value);
      break;

    case PROP_ARCHIVED:
      self->archived = g_value_get_boolean (value);
      break;

    default:
      G_OBJECT_WARN_INVALID_PROPERTY_ID (object, prop_id, pspec);
    }
}

static void
gtd_provider_task_list_model_class_init (GtdProviderTaskListModelClass *klass)
{
  GObjectClass *object_class = G_OBJECT_CLASS (klass);

  object_class->finalize = gtd_provider_task_list_model_finalize;
  object_class->constructed = gtd_provider_task_list_model_constructed;
  object_class->get_property = gtd_provider_task_list_model_get_property;
  object_class->set_property = gtd_provider_task_list_model_set_property;

  properties[PROP_PROVIDER] = g_param_spec_object ("provider",
                                                   "Provider",
                                                   "The provider to model task lists for",
                                                   GTD_TYPE_PROVIDER,
                                                   G_PARAM_READWRITE | G_PARAM_CONSTRUCT_ONLY | G_PARAM_STATIC_STRINGS);

  properties[PROP_ARCHIVED] = g_param_spec_boolean ("archived",
                                                    "Archived",
                                                    "Whether to show archived lists or not",
                                                    FALSE,
                                                    G_PARAM_READWRITE | G_PARAM_CONSTRUCT_ONLY | G_PARAM_STATIC_STRINGS);

  properties[PROP_N_ITEMS] = g_param_spec_uint ("n-items", NULL, NULL,
                                                0, G_MAXUINT, 0,
                                                G_PARAM_READABLE | G_PARAM_STATIC_STRINGS);

  g_object_class_install_properties (object_class, N_PROPS, properties);
}

static void
gtd_provider_task_list_model_init (GtdProviderTaskListModel *self)
{
}

GtdProviderTaskListModel*
gtd_provider_task_list_model_new (GtdProvider *provider,
                                  gboolean     archived)
{
  return g_object_new (GTD_TYPE_PROVIDER_TASK_LIST_MODEL,
                       "provider", provider,
                       "archived", archived,
                       NULL);
}
