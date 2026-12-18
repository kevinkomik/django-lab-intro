# Лабораторная работа «Знакомство с Django»

Вариант 8 — **«Домашняя аптечка»**. Учебный проект на Django: проект `mysite`, приложение `core`, модель `Medicine`.

Сделано по методичке: MTV, маршрутизация, ORM и миграции, админ-панель, шаблоны со списком и карточкой объекта, статические файлы. Дополнительно — форма добавления записи через сайт (`ModelForm` + `CreateView`, пункт 7.4, до 10 баллов).

## Что реализовано

| Пункт методички | Где смотреть |
|---|---|
| 5.1 Проект и приложение | `mysite/`, `core/` |
| 5.2 Первое представление | `core/views.py` → `home`, маршрут `/` |
| 5.4 Настройки для Replit | `mysite/settings.py` → `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` |
| 6.1 Модель по варианту | `core/models.py` → `Medicine` |
| 6.2 Миграции | `core/migrations/0001_initial.py` |
| 6.3 Админ-панель | `core/admin.py` |
| 7.1–7.3 Шаблоны, список, карточка | `core/templates/core/`, `core/views.py` |
| 7.4 Форма добавления (доп.) | `core/forms.py`, `core/views.py` → `MedicineCreateView` |
| 7.5 Оформление | `static/css/style.css` |

Отчёт о работе — в файле [ОТЧЁТ.md](ОТЧЁТ.md), скриншоты — в `docs/screenshots/`.

## Запуск в облачной среде

Лабораторная рассчитана на онлайн-среду — на локальный компьютер устанавливать ничего не нужно. Есть два пути.

### Вариант 1. GitHub Codespaces

**Рекомендуемый.** Это VS Code прямо в браузере, работает в облаке GitHub. Бесплатный план GitHub для личных аккаунтов включает 120 часов вычислений и 15 ГБ хранилища в месяц — карта не нужна, пока не израсходован лимит.

1. Открыть страницу репозитория → зелёная кнопка **Code** → вкладка **Codespaces** → **Create codespace on main**.
2. Подождать 1–2 минуты. Всё установится само: конфигурация в `.devcontainer/devcontainer.json` сама ставит Django из `requirements.txt` и применяет миграции.
3. Создать суперпользователя — в терминале Codespaces (внизу экрана):
   ```
   DJANGO_SUPERUSER_USERNAME=admin DJANGO_SUPERUSER_PASSWORD=admin12345 DJANGO_SUPERUSER_EMAIL=admin@example.com python manage.py createsuperuser --noinput
   ```
4. Запустить сервер:
   ```
   python manage.py runserver 0.0.0.0:8000
   ```
5. Появится всплывающее окно «Открыть в браузере» — порт 8000 уже настроен как публичный. Либо открыть вкладку **Ports** и скопировать ссылку вида `https://<имя>-8000.app.github.dev`.

Полученную ссылку можно вставить в отчёт и отправить преподавателю — она открывается у любого.

### Вариант 2. Replit

1. На [replit.com](https://replit.com) нажать **Create Repl** → вкладка **Import from GitHub** → вставить адрес этого репозитория.
2. В открывшемся Shell выполнить по очереди:

```
pip install -r requirements.txt
python manage.py migrate
```

3. Создать суперпользователя. В консоли Replit интерактивный ввод пароля иногда работает нестабильно, поэтому надёжнее так (этот же способ рекомендует методичка):

```
DJANGO_SUPERUSER_USERNAME=admin \
DJANGO_SUPERUSER_PASSWORD=admin12345 \
DJANGO_SUPERUSER_EMAIL=admin@example.com \
python manage.py createsuperuser --noinput
```

4. По желанию — заполнить базу демонстрационными записями одной командой:

```
python manage.py seed_demo
```

5. Нажать **Run**. Сервер поднимется на `0.0.0.0:8000`, страница откроется в webview.

> **Внимание:** у Replit бесплатный план для новых проектов закрыт — при импорте он предлагает перейти на платный. Если подписки нет, используйте вариант 1.

Если сервер не поднялся сам, запустить вручную:

```
python manage.py runserver 0.0.0.0:8000
```

**Почему это работает без дополнительных настроек.** Облачная среда выдаёт публичный домен вида `*.replit.dev` или `*.app.github.dev`, а не `localhost`. Из-за этого Django отклоняет запросы с ошибкой `DisallowedHost`, а формы — с `CSRF verification failed`. В `settings.py` уже прописано:

```python
ALLOWED_HOSTS = ["*"]
CSRF_TRUSTED_ORIGINS = [
    "https://*.replit.dev",
    "https://*.repl.co",
    "https://*.app.github.dev",
]
```

`ALLOWED_HOSTS = ["*"]` допустим только в учебном проекте; в рабочем приложении список хостов делают явным.

## Запуск локально

```powershell
python -m venv venv
venv\Scripts\python.exe -m pip install -r requirements.txt
venv\Scripts\python.exe manage.py migrate
venv\Scripts\python.exe manage.py runserver
```

Открыть http://127.0.0.1:8000/

## Адреса

| Адрес | Что показывает |
|---|---|
| `/` | главная страница «Hello, Django!» |
| `/medicines/` | список всех лекарств |
| `/medicines/<id>/` | карточка одного лекарства |
| `/medicines/add/` | форма добавления (дополнительное задание) |
| `/admin/` | административная панель |

Суперпользователь: `admin` / `admin12345`.

## Структура

```
mysite/          конфигурация проекта: settings.py, urls.py, wsgi.py
core/            приложение: модели, админка, представления, формы, маршруты
  templates/     шаблоны (base, home, список, карточка, форма)
  migrations/    миграции базы данных
static/css/      стили страниц
docs/screenshots/  скриншоты для отчёта
```
