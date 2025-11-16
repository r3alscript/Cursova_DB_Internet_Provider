# 🌐 Internet Provider Web System

**Internet Provider Web System** — це повнофункціональна платформа провайдера інтернет‑послуг.  
Система підтримує реєстрацію користувачів, особистий кабінет, тарифи, підключення, тікети, історію оплат, зміну пароля та адміністрування.  
(У рамках курсової не реалізовані реальні транзакції — списання виконувалося через поле `balance` моделі **Customer**.)

---

## 🚀 Project Setup

### 1️⃣ Configure Environment Files

1. Перейменуйте файли:
   - `.env-tmp` → **`.env`**
   - `.env.docker-tmp` → **`.env.docker`**

2. Заповніть свої значення:
   - `SECRET_KEY`
   - `DB_HOST`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`
   - Інші змінні, які використовуються у проєкті.

---

### 2️⃣ Create Virtual Environment (Local Setup)

```bash
python -m venv venv
```

#### Activate venv:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

---

### 3️⃣ Start Docker Containers

1. Зупиніть попередні контейнери (якщо такі існують):
   ```bash
   docker-compose down
   ```

2. Запустіть сервіс:
   ```bash
   docker-compose up --build
   ```

Система автоматично підніме:
- Django backend  
- MSSQL  
- Gunicorn + Nginx  
- Статичні та медіафайли  
- Та завантажить залежності з `requirements.txt` в `venv`

---

### 4️⃣ Apply Migrations

```bash
docker-compose exec web python manage.py makemigrations
docker-compose exec web python manage.py migrate
```

---

### 5️⃣ Create Superuser & Login to Admin Panel

1. Створіть суперкористувача:
   ```bash
   docker-compose exec web python manage.py createsuperuser
   ```

2. Перейдіть у панель адміністратора:
   http://localhost/admin

3. Увійдіть, використовуючи дані суперкористувача.

4. Заповність моделі **Tariffs** та **Equipment**, щоб система працювала коректно.

---

## 🛠 Technologies

- **Python 3.11-slim**
- **Django 4.2.26**
- **Docker**
- **MSSQL**
- **Gunicorn + Nginx**
- **CSS / JS**

