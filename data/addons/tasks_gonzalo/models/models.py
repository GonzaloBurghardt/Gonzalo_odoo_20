from dataclasses import field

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


class Sprint(models.Model):
    _name = 'tasks_gonzalo.sprint'
    _description = 'Sprints del proyecto'

    name = fields.Char(string= "Nombre")
    description = fields.Text(string= "Descripción")

    start_date = fields.Date(
        string= "Fecha de inicio",
        required= True,
        help= "Introduce aquí la fecha de inicio del sprint"
    )

    end_date = fields.Date(
            string= "Fecha de fin",
            help= "Introduce aquí la fecha de finalización del sprint"
    )

    task_ids = fields.One2many(
        'tasks_gonzalo.task',
        'sprint_id',
        string="Tareas del sprint"
    )


    class Technology(models.Model):
        _name = 'tasks_gonzalo.technology'
        _description = 'Tecnología'

        name = fields.Char(
            string="Nombre",
            required=True,
            help="Nombre de la tecnología"
        )

        description = fields.Text(
            string="Descripción",
            help="Breve descripción de la tecnología"
        )

        image = fields.Image(
            string="Logo",
            max_width=256,
            max_height=256,
            help="Logo de la tecnología"
        )

        task_ids = fields.Many2many(
            'tasks_gonzalo.task',
            string="Tareas",
            help="Tareas en las que se usa esta tecnología"
        )