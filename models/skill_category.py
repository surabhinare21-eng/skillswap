from odoo import models, fields

class SkillCategory(models.Model):
    _name = 'skill.category'
    _description = 'Skill Category'

    name = fields.Char(required=True)
    description = fields.Text()
