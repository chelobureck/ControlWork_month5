# Django Blog API

Это REST API для блога, написанное на Django Rest Framework.

## Функционал

- **Посты**: Создание, чтение, обновление и удаление постов.
- **Комментарии**: Добавление и просмотр комментариев к постам.
- **Аутентификация**: Регистрация и вход (Token Auth).
- **Права доступа**: Только авторы могут редактировать/удалять свои посты и комментарии.
- **Документация**: Swagger и ReDoc.

## Установка и запуск

1.  **Клонируйте репозиторий:**
    ```bash
    git clone <ссылка_на_репозиторий>
    cd <папка_проекта>
    ```

2.  **Создайте и активируйте виртуальное окружение:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # Для Linux/macOS
    # venv\Scripts\activate  # Для Windows
    ```

3.  **Установите зависимости:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Настройте переменные окружения:**
    Создайте файл `.env` на основе `.env.example` и заполните его своими данными.
    ```bash
    cp .env.example .env
    ```

5.  **Примените миграции:**
    ```bash
    python manage.py migrate
    ```

6.  **Запустите сервер:**
    ```bash
    python manage.py runserver
    ```

## Документация API

После запуска сервера документация доступна по адресам:
- Swagger: [http://127.0.0.1:8000/swagger/](http://127.0.0.1:8000/swagger/)
- ReDoc: [http://127.0.0.1:8000/redoc/](http://127.0.0.1:8000/redoc/)

## Эндпоинты

### Пользователи
- `POST /api/v1/users/register/` - Регистрация
- `POST /api/v1/users/autherization/` - Вход (получение токена)
- `GET /api/v1/users/confirm/` - Подтверждение регистрации

### Посты
- `GET /api/v1/posts/` - Список постов
- `POST /api/v1/posts/` - Создать пост
- `GET /api/v1/posts/{id}/` - Детали поста
- `PUT /api/v1/posts/{id}/` - Обновить пост
- `DELETE /api/v1/posts/{id}/` - Удалить пост

### Комментарии
- `GET /api/v1/posts/{post_id}/comments/` - Список комментариев к посту
- `POST /api/v1/posts/{post_id}/comments/` - Добавить комментарий
- `GET /api/v1/posts/{post_id}/comments/{id}/` - Детали комментария
