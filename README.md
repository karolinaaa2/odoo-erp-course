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