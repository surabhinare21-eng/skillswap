from odoo import models, fields


class SkillSwapAdmin(models.Model):
    _name = 'skill.swap.admin'
    _description = 'Skill Swap Admin'

    name = fields.Char(string="Name", required=True)
    email = fields.Char(string="Email")
