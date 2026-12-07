# Бібліотека / прокат (library_rental)

Трек A курсу «ERP-CRM системи». Практичне заняття 1: налаштування середовища Odoo 19 та перший модуль.

## Що згенерував AI-асистент

Інструмент: GitHub Copilot (Free), чат у VS Code.

**Промпт 1** (перевірка роботи асистента):
> Explain the directory structure of odoo/addons

**Промпт 2** (каркас модуля):
> Create a skeleton for an Odoo 19 module custom_addons/library_rental: __manifest__.py, root __init__.py, empty packages models/, views/, security/ (with __init__.py where needed). depends only on base. Do not add anything extra. Version 19.0.1.0.0, license LGPL-3.

**Результат:** Copilot створив `__manifest__.py` (лише name, version, license, depends), кореневий `__init__.py` та `models/__init__.py`. Створення папок `views/` і `security/` було відхилено.

## Що я виправила вручну

- У `__manifest__.py` додано поля, яких не було: `category` (Services), `summary`, `data`, `installable`, `application`.
- Перевірено `depends`: лише `base`, без `mail`, `crm`, `sale`. Зайві залежності сповільнюють запуск, а модуль поки не використовує їхні моделі.
- Перевірено `version` (19.0.1.0.0) і `license` (LGPL-3).
- Перевірено, що кореневий `__init__.py` містить `from . import models`, а `models/__init__.py` існує.
- Папки `views/` і `security/` створено вручну, у кожну додано `.gitkeep`, щоб Git відстежував порожні папки. `__init__.py` у `views/` не потрібен, бо там буде XML, а не Python.
- Модуль встановлено через інтерфейс Odoo (режим розробника, Update Apps List) без помилок у логах.

## Обраний дизайн зв’язків і чому

- **Book–Copy (1:N):** одна бібліографічна книга може мати кілька фізичних примірників. `copy_ids` — One2many, а обов’язковий `book_id` у примірнику — Many2one.
- **Copy–Loan (1:N):** кожен запис видачі стосується конкретного примірника; за задумом одночасно має бути не більш як одна активна видача на примірник. Саме це правило й іншу бізнес-логіку на цьому занятті ще не реалізовано.
- **Member:** обрано окрему модель `library.member`, а не `_inherits` від `res.partner`: для навчального обліку достатньо імені й контактів, а номер читацького квитка має власне унікальне SQL-обмеження.
- **Loan прив’язана до Copy, а не до назви книги:** видають фізичний примірник з інвентарним номером. Це дозволяє розрізняти однакові копії й зберігати історію того, який саме примірник видали та повернули.
- `ondelete='restrict'` на всіх трьох Many2one у Copy/Loan не дозволяє видалити книгу, примірник або читача, на яких посилаються пов’язані записи. Це захищає історію замість непомітного cascade-видалення.
- Зв’язки One2many (`Book.copy_ids`, `Copy.loan_ids`, `Member.loan_ids`) показують дочірні записи через їхні зворотні Many2one; вони не створюють окремого стовпця у дочірній таблиці.

## Відхилення від рекомендованої структури

- Немає відхилень від заданої структури. `library.member` реалізовано як окрему модель (варіант а).

## ORM-запити в Odoo shell

Запустити `odoo-bin shell -d <база>` після встановлення модуля й завантаження демо-даних. Команди нижче вводити в shell послідовно. Вони не викликають `env.cr.commit()` — зміни не фіксуються вручну, якщо цього окремо не потрібно.

```python
from odoo import fields

Book = env['library.book']
Copy = env['library.copy']
Loan = env['library.loan']

# a) Перевіряємо пошук книг конкретного автора через домен author.
author_books = Book.search([('author', '=', 'Леся Українка')])
print('Книги авторки Леся Українка:', author_books.mapped('name'))

# b) Рахуємо вільні примірники конкретної книги двома способами для звірки.
book = env.ref('library_rental.book_forest_song')
active_loans = Loan.search([
    ('state', '=', 'active'),
    ('copy_id.book_id', '=', book.id),
])
loaned_copy_ids = active_loans.mapped('copy_id').ids
free_copies_by_domain = Copy.search([
    ('book_id', '=', book.id),
    ('id', 'not in', loaned_copy_ids),
])
all_book_copies = Copy.search([('book_id', '=', book.id)])
free_copies_by_loop = all_book_copies.filtered(
    lambda copy: not copy.loan_ids.filtered(lambda loan: loan.state == 'active')
)
print('Вільні примірники (домен):', len(free_copies_by_domain))
print('Вільні примірники (цикл по recordset):', len(free_copies_by_loop))

# c) Перевіряємо пошук усіх прострочених активних видач.
today = fields.Date.context_today(env.user)
overdue_loans = Loan.search([
    ('state', '=', 'active'),
    ('due_date', '<', today),
])
print('Прострочені активні видачі:', [
    (loan.id, loan.book_id.name, loan.copy_id.inventory_number,
     loan.member_id.name, loan.due_date)
    for loan in overdue_loans
])

# d) Створюємо видачу на вільний примірник і одразу закриваємо її.
copy = env.ref('library_rental.copy_forest_song_02')
member = env.ref('library_rental.member_ira')
new_loan = Loan.create({
    'copy_id': copy.id,
    'member_id': member.id,
    'loan_date': today,
    'due_date': today,
})
new_loan.write({'state': 'returned', 'return_date': today})
print('Створено й одразу повернено видачу:', new_loan.id, new_loan.state)
```

## Згенеровано AI без правок

- У цій частині практичної AI підготував моделі `Book`, `Copy`, `Member`, `Loan`, XML-представлення та меню, ACL, демо-дані й приклади ORM-запитів. Після генерації ручних змін цих файлів користувачем у межах цієї сесії не зафіксовано.
- У початковому варіанті `Copy` мав поле `name` і `book_id` з `ondelete='cascade'`. У фінальному варіанті назву примірника замінено на обов’язковий `inventory_number`, а `book_id` використовує `ondelete='restrict'`, щоб не видаляти примірники разом із книгою.
- `required=True` встановлено для назви книги, зв’язку примірника з книгою, інвентарного номера, імені й номера читацького квитка, а також примірника й читача у видачі. Дати повернення та строку повернення залишені необов’язковими.
- Для всіх Many2one задано `ondelete='restrict'`; жоден не використовує `cascade`.

## Виправлено вручну

- На початковому етапі вручну доповнено маніфест метаданими та списком `data`, перевірено залежність `base`, версію й ліцензію; також створено порожні `views/` і `security/` з `.gitkeep`. Після додавання файлів `.gitkeep` із цих папок прибрано.
- У коді моделей і представлень цієї частини практичної окремих ручних правок користувачем не зафіксовано. Помилку оновлення спричинив незапущений повторно Odoo-процес: її усунуто перезапуском сервера й оновленням модуля, а не редагуванням коду.