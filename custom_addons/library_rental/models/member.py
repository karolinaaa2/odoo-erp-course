from odoo import fields, models


# Обрано окрему модель, а не делегування через _inherits від res.partner.
class LibraryMember(models.Model):
    _name = 'library.member'
    _description = 'Читач бібліотеки'

    name = fields.Char(string='Ім’я', required=True)
    email = fields.Char(string='Електронна пошта')
    phone = fields.Char(string='Телефон')
    membership_number = fields.Char(string='Номер читацького квитка', required=True)
    loan_ids = fields.One2many(
        'library.loan',
        'member_id',
        string='Видачі',
    )

    _membership_number_unique = models.Constraint(
        'UNIQUE(membership_number)',
        'Номер читацького квитка має бути унікальним.',
    )
