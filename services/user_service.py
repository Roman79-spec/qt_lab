from models import SessionLocal
from models.users import Users

from security.hashed_passsword import hashed_password, check_password

class UserService():
    def authenticate(self, login, password):
        if not login or not password:
            return False, 'Введите логин или пароль'
        
        with SessionLocal() as db:
            user = db.query(Users).filter(Users.login == login).first()
            if not user or not check_password(password, user.hashed_password):
                return False, 'Неверный логин или пароль'
            return True, f'Добро пожаловать {user.name}, {user.surname} - {user.role}'
    
    def add_user(user: dict):
        required = ['surname', 'name', 'password', 'role']
        for field in required:
            if not user.get(field):
                return False, 'Заполните все обязательные поля'
            
        with SessionLocal() as db:
            if 'login' in user and user['login']:
                check_login = db.query(Users).filter(Users.login==field.value).first()
                if check_login is not None:
                    return False, 'Логин уже существует'
            user_l = Users(surname=user.get('surname'),
                            name=user.get('name'),
                            middlename=user.get('middlename'),
                            login=user.get('login'),
                            password=hashed_password(user.get('password')),
                            role=user.get('role'))
                
            db.add(user_l)
            db.commit()
        
        return True, 'Пользователь успешно добавлен'
            
            
