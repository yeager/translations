/* gtd-new-task-list-dialog.h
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

#pragma once

#include <adwaita.h>

#include "gtd-provider.h"

G_BEGIN_DECLS

#define GTD_TYPE_NEW_TASK_LIST_DIALOG (gtd_new_task_list_dialog_get_type())

G_DECLARE_FINAL_TYPE (GtdNewTaskListDialog, gtd_new_task_list_dialog, GTD, NEW_TASK_LIST_DIALOG, AdwDialog)

GtdNewTaskListDialog *gtd_new_task_list_dialog_new (GtdProvider *provider);

G_END_DECLS
