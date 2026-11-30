from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 1. Строка подключения. Формат: dialect+driver://username:password@host:port/database
# Мы используем localhost, так как Docker пробросил порт 5432 на твой компьютер
DATABASE_URL = "postgresql://todo_user:todo_password@localhost:5432/todo_db"

# 2. Engine — это "двигатель", который управляет пулом соединений с базой данных
engine = create_engine(DATABASE_URL)

# 3. SessionLocal — это фабрика. Каждый раз, когда нам нужно поработать с БД,
# мы будем вызывать SessionLocal(), чтобы получить новую сессию (как одно соединение)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Base — это базовый класс для всех наших моделей.
# От него будут наследоваться все таблицы (например, Todo)
Base = declarative_base()