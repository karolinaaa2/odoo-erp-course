from odoo import fields, models


class LibraryLoan(models.Model):
    _name = 'library.loan'
    _description = 'Видача книги'

    # restrict зберігає історію видач: примірник із видачами не можна видалити.
    copy_id = fields.Many2one(
        'library.copy',
        string='Примірник',
        required=True,
        ondelete='restrict',
    )
    # restrict зберігає історію видач: читача з видачами не можна видалити.
    member_id = fields.Many2one(
        'library.member',
        string='Читач',
        required=True,
        ondelete='restrict',
    )
    loan_date = fields.Date(
        string='Дата видачі',
        default=lambda self: fields.Date.context_today(self),
    )
    due_date = fields.Date(string='Повернути до')
    return_date = fields.Date(string='Дата повернення')
    state = fields.Selection(
        [
            ('active', 'Активна'),
            ('returned', 'Повернена'),
        ],
        string='Статус',
        default='active',
    )
    # restrict відповідає полі книги примірника; це readonly related без окремого FK.
    book_id = fields.Many2one(
        related='copy_id.book_id',
        string='Книга',
        readonly=True,
        store=False,
        ondelete='restrict',
    )
    book_author = fields.Char(
        related='copy_id.book_id.author',
        string='Автор',
        readonly=True,
        store=False,
    )
