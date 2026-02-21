![Course logo](assets/logo_tg_bot.png)

# Telegram-бот на Python (aiogram v3) — локально + Docker-ready

Этот репозиторий — учебный проект из [курса на Stepik](https://stepik.org/course/270232):  


Курс — практическое введение в разработку Telegram-ботов на Python с помощью **aiogram v3**: от получения токена в BotFather и первого запуска polling до аккуратной архитектуры с роутерами, фильтрами и middleware. В проекте также есть FSM-сценарии, хранение данных в SQLite (aiosqlite), пользовательские настройки и история.

Важно: в этом курсе **нет нейросети** — это базовый курс про Telegram-бота и инфраструктуру проекта. Продолжение с AI-ассистентом будет вынесено в отдельный курс.

---

## Requirements
- Python 3.10+ (рекомендуется 3.11+)
- Telegram Bot Token (BotFather)
- (Опционально для финального модуля) Docker + docker-compose

---

## Setup (local)

### 1) Установка зависимостей
```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
.venv\Scripts\activate   # Windows (PowerShell)

pip install -r requirements.txt
```

### 2) Настройка окружения
Создайте .env на основе .env.example:

```bash
cp .env.example .env
```
Отредактируйте .env

---
## Run
```bash
python -m app.main
```
Бот работает через polling.

---

## Запуск через Docker Compose

### Запуск
```bash
docker compose up --build
```
--build заставит пересобрать образ, если код изменился.

### Запуск в фоне
```bash
docker compose up -d --build
```

### Остановка (в фоне)
```bash
docker compose down
```

### Просмотр логов
Если запустили в фоне (-d), логи смотрим так:
```bash
docker compose logs -f bot
```