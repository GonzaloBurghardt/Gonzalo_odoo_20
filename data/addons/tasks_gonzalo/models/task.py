from dataclasses import field
from datetime import timedelta

from odoo import models, fields, api


class Task(models.Model):
    _name = 'tasks_gonzalo.task'
    _description = 'Tareas de desarrollo'

    name = fields.Char(string= "Nombre")
    description = fields.Text(string= "Descripción")

    start_date = fields.Date(
        string= "Fecha de inicio",
        required= True,
        help= "Introduce aquí la fecha de inicio de la tarea"
    )

    end_date = fields.Date(
            string= "Fecha de fin",
            help= "Introduce aquí la fecha de finalización de la tarea"
    )

    id_done = fields.Boolean(
        string= "Tarea finalizada",
        help= "Marca si la tarea ha sido finalizada"
    )

    # En la clase Task de models.py
    code = fields.Char(
        string="Código",
        compute="_compute_code",
        help="Código generado automáticamente a partir del sprint")

    priority = fields.Selection(
        string= "Prioridad",
        selection= [
            ('low', 'Baja'),
            ('medium', 'Media'),
            ('high', 'Alta')
        ],
        help= "Selecciona la prioridad de la tarea"
    )

    sprint_id = fields.Many2one(
        'tasks_gonzalo.sprint',
        string="Sprint",
        ondelete='set null',
        help="Sprint al que pertenece esta tarea"
    )

    technology_ids = fields.Many2many(
        'tasks_gonzalo.technology',
        string="Tecnologías",
        help="Tecnologías que se usan en esta tarea"
    )


    @api.depends('sprint_id.name')
    def _compute_code(self):
        for task in self:
            if not task._origin.id:
                task.code = False
            elif not task.sprint_id:
                task.code = "TSK_" + str(task._origin.id)
            else:
                task.code = task.sprint_id.name.upper() + "_" + str(task._origin.id)