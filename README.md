# РКИС. Лабораторная работа № 2

Модели услуг, боксов и заявок автомойки. Схема базы данных находится в Booking.drawio.

## Локальный запуск

В терминале Windows PowerShell из папки проекта выполни команды для Python 3.12.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata demo
python manage.py createsuperuser
python manage.py runserver 8002
```

Открой http://127.0.0.1:8002/admin/

Для входа в административную панель используй учётную запись, созданную командой createsuperuser.

Проект предназначен для локальной разработки. Ключ Django создаётся при первом запуске.
