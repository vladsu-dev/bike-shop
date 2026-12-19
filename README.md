# Bike Shop

[![Tests](https://github.com/vladsu-dev/bike-shop/actions/workflows/tests.yml/badge.svg)](https://github.com/vladsu-dev/bike-shop/actions/workflows/tests.yml)

Веб-магазин велосипедов на Django: каталог, карточка велосипеда и оформление заказа со списанием комплектующих со склада. Учебный проект курса **Python Developer** на [Hyperskill](https://hyperskill.org/) (проект *Bike Shop*).

## Возможности

- **Каталог** `/bikes/` — список велосипедов;
- **Карточка** `/bikes/<id>/` — рама, покрышки, седло, корзина и описание;
- **Заказ** — на той же странице: имя, фамилия, телефон. Если всех нужных деталей хватает, создаётся заказ, а со склада в одной транзакции списываются 1 рама, 1 седло, 2 покрышки и корзина (если она есть у велосипеда);
- если деталей не хватает, форма не показывается, а выводится сообщение «Unfortunately, this bike is currently not available»;
- **Страница заказа** `/order/<id>/` — номер заказа и подтверждение для клиента;
- **Админка** `/admin/` — все модели зарегистрированы: можно управлять деталями, велосипедами и заказами.

## Модели

| Модель | Поля |
|---|---|
| `Frame`, `Seat` | `color`, `quantity` |
| `Tire` | `type`, `quantity` |
| `Basket` | `quantity` |
| `Bike` | `name`, `description`, `has_basket`, FK `frame`, `tire`, `seat` |
| `Order` | FK `bike`, `name`, `surname`, `phone_number`, `status` |

## Запуск

Нужен Python 3.12+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo        # 3 демо-велосипеда и запчасти на складе
python manage.py runserver
```

Откройте [http://127.0.0.1:8000/bikes/](http://127.0.0.1:8000/bikes/). Команда `seed_demo` ничего не делает, если велосипеды уже есть. Для доступа в админку создайте суперпользователя: `python manage.py createsuperuser`.

Переменные окружения: `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`.

## Структура

```text
bike-shop/
├── manage.py
├── bikeshop/                 # настройки, URL
└── shop/
    ├── models.py             # Frame, Seat, Tire, Basket, Bike, Order
    ├── views.py              # каталог, карточка, оформление заказа, страница заказа
    ├── admin.py
    ├── management/commands/seed_demo.py
    ├── templates/shop/       # bikes_list.html, bike_detail.html, order_page.html
    ├── migrations/0001_initial.py
    └── tests.py              # 5 тестов
```

## Тесты

```bash
python manage.py check
python manage.py test
```

Проверяются: вывод каталога, доступность формы заказа, создание заказа с уменьшением остатков всех деталей, отказ при нехватке рамы (заказ не создаётся), 404 для неизвестного велосипеда.

> Учебный проект рассчитан на SQLite и небольшую нагрузку: конкурентные заказы не защищены блокировкой строк. Для production понадобились бы `select_for_update` или атомарные `F`-выражения.

## Чему научился

- проектировать модели и связи «многие к одному»;
- использовать `transaction.atomic` при оформлении заказа;
- проверять остатки деталей и не показывать форму, если заказ невозможен;
- писать собственные management-команды для наполнения демо-данными;
- тестировать бизнес-логику через `django.test.TestCase` и тестовый клиент.

## Лицензия

[MIT](LICENSE) © 2026 Vladislav Subarev.
