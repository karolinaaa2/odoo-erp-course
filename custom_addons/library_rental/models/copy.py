from odoo import fields, models


class LibraryCopy(models.Model):
    _name = 'library.copy'
    _description = 'Примірник книги'
    _rec_name = 'inventory_number'

    # restrict зберігає примірники: книгу не можна видалити, поки вони на неї посилаються.
    book_id = fields.Many2one(
        'library.book',
        string='Книга',
        required=True,
        ondelete='restrict',
    )
    inventory_number = fields.Char(string='Інвентарний номер', required=True)
    condition = fields.Selection(
        [
            ('new', 'Новий'),
            ('good', 'Добрий'),
            ('damaged', 'Пошкоджений'),
        ],
        string='Стан',
        default='good',
    )
    loan_ids = fields.One2many(
        'library.loan',
        'copy_id',
        string='Видачі',
    )
