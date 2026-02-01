1. Клонируйте репозиторий:
   git clone git@github.com:Nana22121/HabitsRPG.git
   cd Habits

2. Создайте и активируйте виртуальное окружение:  
    python -m venv venv
    .\venv\Scripts\activate

3. Установите зависимости:
    pip install -r requirements.txt 

4. Выполните миграции:
    python manage.py migrate

5. Создайте суперпользователя (админа):
    python manage.py createsuperuser

6. Запустите сервер:
    python manage.py runserver

7. Перейдите по ссылке http://127.0.0.1 в терминале с помощью Ctrl + клик 