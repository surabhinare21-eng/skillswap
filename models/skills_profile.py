from odoo import models, fields, api
from odoo.exceptions import ValidationError


class SkillSwapProfile(models.Model):
    _name = 'skill.swap.profile'
    _description = 'Skill Swap Profile'

    name = fields.Char(required=True)
    location = fields.Char()
    profile_photo = fields.Binary()

    skills_offered = fields.Many2many(
        'skill.category',
        string='Skills Offered'
    )

    skills_wanted = fields.Many2many(
        'skill.category',
        relation='wanted_skills_rel',
        string='Skills Wanted'
    )

    availability = fields.Selection([
        ('weekdays', 'Weekdays'),
        ('weekends', 'Weekends'),
        ('evenings', 'Evenings'),
        ('fulltime', 'Full Time')
    ])

    is_public = fields.Boolean(default=True)

    user_id = fields.Many2one('res.users')

    rating = fields.Float(compute='_compute_rating')

    feedback_count = fields.Integer(
        compute='_compute_feedback_count'
    )

    active = fields.Boolean(default=True)

    @api.depends('name')
    def _compute_rating(self):
        for rec in self:
            feedbacks = self.env['skill.swap.feedback'].search([
                ('reviewee_id', '=', rec.id)
            ])

            if feedbacks:
                rec.rating = sum(feedbacks.mapped('rating')) / len(feedbacks)
            else:
                rec.rating = 0

    def _compute_feedback_count(self):
        for rec in self:
            rec.feedback_count = self.env['skill.swap.feedback'].search_count([
                ('reviewee_id', '=', rec.id)
            ])
