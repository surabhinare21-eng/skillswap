from odoo import models, fields


class SkillSwapRequest(models.Model):
    _name = 'skill.swap.request'
    _description = 'Skill Swap Request'

    requester_id = fields.Many2one(
        'skill.swap.profile',
        string="Requester",
        required=True
    )

    receiver_id = fields.Many2one(
        'skill.swap.profile',
        string="Receiver",
        required=True
    )

    offered_skill_id = fields.Char(
        string="Offered Skill"
    )

    wanted_skill_id = fields.Char(
        string="Wanted Skill"
    )

    message = fields.Text(
        string="Message"
    )

    status = fields.Selection([
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled')
    ], default='pending')

    request_date = fields.Datetime(
        string="Request Date",
        default=fields.Datetime.now
    )

    def action_accept(self):
        self.status = 'accepted'

    def action_reject(self):
        self.status = 'rejected'

    def action_cancel(self):
        self.status = 'cancelled'


