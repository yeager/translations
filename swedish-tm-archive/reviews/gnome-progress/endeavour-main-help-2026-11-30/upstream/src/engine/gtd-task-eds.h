/* gtd-task-eds.h
 *
 * Copyright (C) 2017-2020 Georges Basile Stavracas Neto <georges.stavracas@gmail.com>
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

#ifndef GTD_TASK_EDS_H
#define GTD_TASK_EDS_H

#include "gtd-eds.h"
#include "gtd-task.h"

G_BEGIN_DECLS

#define GTD_TYPE_TASK_EDS (gtd_task_eds_get_type())

G_DECLARE_FINAL_TYPE (GtdTaskEds, gtd_task_eds, GTD, TASK_EDS, GtdTask)

GtdTask*             gtd_task_eds_new                            (ECalComponent      *component);

ECalComponent*       gtd_task_eds_get_component                  (GtdTaskEds         *self);

void                 gtd_task_eds_set_component                  (GtdTaskEds         *self,
                                                                  ECalComponent      *component);

void                 gtd_task_eds_apply                          (GtdTaskEds          *self);

void                 gtd_task_eds_revert                         (GtdTaskEds          *self);

G_END_DECLS

#endif /* GTD_TASK_EDS_H */

