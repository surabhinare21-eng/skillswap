from odoo import models, fields

class SkillSwapFeedback(models.Model):
    _name = 'skill.swap.feedback'
    _description = 'Skill Swap Feedback'

    swap_request_id = fields.Many2one(
        'skill.swap.request'
    )

    reviewer_id = fields.Many2one(
        'skill.swap.profile'
    )

    reviewee_id = fields.Many2one(
        'skill.swap.profile'
    )

    rating = fields.Integer()

    feedback = fields.Text()


