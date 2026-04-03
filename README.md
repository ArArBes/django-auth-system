# Система аутентификации и авторизации на Django REST Framework

Backend-приложение реализует **собственную систему аутентификации и авторизации** на базе Django + DRF + JWT,
имеет собственную схему RBAC.

---

## Технологии

- Python 3.10+
- Django 6.0+
- Django REST Framework
- `rest_framework_simplejwt` (JWT‑аутентификация)
- SQLite 
- `drf-spectacular` 

---

## Установка и запуск

### 1. Клонирование репозитория

```bash
git clone <repo-url>
cd <repo-name>
```

### 2. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 3. Настройка базы данных

Приложение использует SQLite как базу данных по умолчанию.  

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": "db.sqlite3",
    }
}
```

### 4. Выполнение миграций

```bash
python manage.py makemigrations
python manage.py migrate
```

Эти команды создают необходимые таблицы в БД (включая `User`, `Role`, `Permission`, `UserRole`, `RolePermission`).

---

## Загрузка тестовых данных

Приложение поставляется с **тестовыми данными**, включающими:

- пользователей `user1`, `moderator1`, `admin1`,
- роли `user`, `moderator`, `admin`,
- права `profile:read`, `profile:update`, `profile:delete`.

Загрузка тестовых данных:

```bash
python manage.py roles_permissions
python manage.py load_users
```

---

## Эндпоинты API

Все эндпоинты доступны по префиксу `/api/v1/`.

### 1. Пользователи (`/api/v1/users/`)

- `POST /api/v1/users/register/` - регистрация пользователя (имя, email, пароль).
- `POST /api/v1/users/login/` - вход по email и паролю (возвращает `access` и `refresh` токены JWT).
- `POST /api/v1/users/logout/` - выход из системы (через `blacklist` JWT).
- `POST /api/v1/users/refresh/` - обновление `access` токена.

### 2. Профили (`/api/v1/profiles/`)

- `GET /api/v1/profiles/get/me` - получить свой профиль.
- `GET /api/v1/profiles/get/<id>/` - получить профиль другого пользователя.
- `PATCH /api/v1/profiles/update/` - обновить свой профиль (email, имя, пароль).
- `DELETE /api/v1/profiles/delete/` - удалить свой аккаунт (мягкое удаление: `is_active=False`).

### 3. Роли и права (`/api/v1/permissions/`)

- `GET /api/v1/permissions/roles/` - получить список ролей.
- `POST /api/v1/permissions/roles/` - создать новую роль.
- `PUT /api/v1/permissions/roles/<id>/` - обновить роль.
- `DELETE /api/v1/permissions/roles/<id>/` - удалить роль.
- `GET /api/v1/permissions/permissions/` - получить список прав.

---

## Схема базы данных

Приложение использует следующие таблицы:

- `users_user` - пользователи (email, is_active, и т.д.).
- `permissions_role` - роли (`user`, `moderator`, `admin`).
- `permissions_permission` - права (`profile:read`, `profile:update`, `profile:delete`).
- `permissions_userrole` - связь пользователь–роль.
- `permissions_rolepermission` - связь роль–право.

---

## Разграничение прав

Система авторизации работает следующим образом:

- **JWT** используется для аутентификации.  
  После входа в систему `access` токен передаётся в заголовке `Authorization: Bearer <token>`.
- **Роли и права** хранятся в БД и управляются через API `/api/v1/permissions/`.
- **Класс `ProfilePermissions`** проверяет:
  - есть ли у пользователя право `profile:read`/`profile:update`/`profile:delete`,
  - является ли профиль, к которому обращается пользователь, **своим** (для `user` и `admin`) или **любым** (для `moderator` и `admin`).

### Права по ролям

- `user`:
  - может читать, обновлять и удалять **свой профиль**.
- `moderator`:
  - может читать любой профиль.
  - не может **редактировать** или **удалять** профили.
- `admin`:
  - может читать, обновлять и удалять любой профиль.
  - может управлять ролями и правами через API.

---

## Тестовые данные

После выполнения:

```bash
python manage.py roles_permissions
python manage.py load_users
```

будут созданы следующие пользователи:

- `user1@example.com` - роль `user`.
- `moderator1@example.com` - роль `moderator`.
- `admin1@example.com` - роль `admin`.

Пароли у всех пользователей - `password`.

Эти данные позволяют демонстрировать работу системы:

- `user1` может редактировать только свой профиль.
- `moderator1` может читать любой профиль, но не редактировать.
- `admin1` может делать всё.

---

## Тестирование API через Swagger

После запуска приложения 

```bash
python manage.py runserver
```

Полную интерактивную документацию и тестирование эндпоинтов можно проводить через Swagger по пути:

`http://localhost:8000/api/v1/swagger-ui/`

На этой странице можно:

- посмотреть все доступные эндпоинты (`/api/v1/users/`, `/api/v1/profiles/`, `/api/v1/permissions/` и т.д.);
- выполнять запросы от лица разных пользователей;
- проверять коды ответов:
  - `401 Unauthorized` - если пользователь не аутентифицирован или токен невалиден;
  - `403 Forbidden` - если пользователь аутентифицирован, но не имеет доступа к ресурсу;
- проверять логику RBAC: как `user`, `moderator` и `admin` по‑разному видят и меняют профили.
