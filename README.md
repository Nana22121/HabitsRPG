1. Клонируйте репозиторий:

   git clone git@github.com:Nana22121/HabitsRPG.git
   
   cd Habits

3. Создайте и активируйте виртуальное окружение:
   
    python -m venv venv
   
    .\venv\Scripts\activate

5. Установите зависимости:
    pip install -r requirements.txt 

6. Выполните миграции:
    python manage.py migrate

7. Создайте суперпользователя (админа):
    python manage.py createsuperuser

8. Запустите сервер:
    python manage.py runserver

9. Перейдите по ссылке http://127.0.0.1 в терминале с помощью Ctrl + клик

10. Дописать в адресной строке http://127.0.0.1/admin, залогиниться под созданным админом, создать привычки для проверки.

11. Перейти еще раз по ссылке с терминала и проверить работоспособность.
