from odoo import fields, models, api
from odoo.exceptions import ValidationError


class Property(models.Model):
    _name = 'property'
    _description = 'Property'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    ref = fields.Char(required='1', default='New', size=30)
    reff = fields.Char(default='new', readonly=1)
    description = fields.Text()
    postcode = fields.Char()
    date_availability = fields.Date(tracking=True)
    expected_price = fields.Float(digits=(6, 2))
    selling_price = fields.Float(tracking=True)
    bedrooms = fields.Integer()
    living_area = fields.Integer()
    diff = fields.Float(compute='_compute_diff', store=True, readonly=1)
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer()
    photo_id = fields.Many2one('ir.attachment', string='Photo')
    image = fields.Binary(string='Property Image', attachment=True)

    garden_orientation = fields.Selection(
        selection=[
            ('north', 'North'),
            ('south', 'South'),
            ('east', 'East'),
            ('west', 'West'),
        ],
        string="Garden Orientation")

    owner_id = fields.Many2one('owner', string='Owner')
    tag_ids = fields.Many2many('tag', string='Tags')
    owner_phone = fields.Char(related='owner_id.phone', readonly=0)
    state = fields.Selection(selection=[
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('sold', 'Sold'),
        ('closed', 'Closed'),
    ], default='draft')
    line_ids = fields.One2many('property.line', 'property_id', string='Lines')
    active = fields.Boolean(default=True)

    def property_xlsx_report(self):
        return {
            'type': 'ir.actions.act_url',
            'url': '/property/excel/report',
        }

    @api.depends('expected_price', 'selling_price')
    def _compute_diff(self):
        for record in self:
            record.diff = record.expected_price - record.selling_price

    @api.onchange('expected_price', 'selling_price')
    def _onchange_diff(self):
        for record in self:
            record.diff = record.expected_price - record.selling_price
            if record.diff < 0:
                record.diff = 0
                return {
                    'warning': {
                        'title': 'Warning',
                        'message': 'The diff has been updated.'
                    }
                }

    _sql_sql_constraints = [
        ('unique_ref', 'unique(ref)', 'this name is exist')
    ]

    @api.constrains('bedrooms')
    def _check_bedrooms_greater_than_zero(self):
        for property in self:
            if property.bedrooms == 0:
                raise ValidationError('please add number of bedrooms!')

    @api.model_create_multi
    def create(self, vals):
        res = super(Property, self).create(vals)
        print('inside create method')
        return res

    @api.model
    def _search(self, domain, offset=0, limit=None, order=None, access_rights_uid=None):
        res = super(Property, self)._search(domain, offset=0, limit=None, order=None, access_rights_uid=None)
        print('inside search method')
        return res

    def write(self, vals):
        res = super(Property, self).write(vals)
        print('inside write method')
        return res

    def unlink(self):
        res = super(Property, self).unlink()
        print('inside unlink method')
        return res

    def action_sold(self):
        for record in self:
            print("inside sold method")
            record.state = 'sold'

    def action_closed(self):
        for record in self:
            print("inside closed method")
            record.state = 'closed'

    def action_open_change_state_wizard(self):
        action = self.env['ir.actions.actions']._for_xml_id('real_state.change_state_wizard_action')
        action['context'] = {'default_property_id': self.id}
        return action

    def action_open_related_owner(self):
        action = self.env['ir.actions.actions']._for_xml_id('real_state.owner_action')
        view_id = self.env.ref('real_state.view_owner_form').id
        action['res_id'] = self.owner_id.id
        action['views'] = [[view_id, 'form']]
        return action


class PropertyLine(models.Model):
    _name = 'property.line'
    _description = 'Property Line'
    property_id = fields.Many2one('property', string='Property')
    area = fields.Float()
    description = fields.Char()
