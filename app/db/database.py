from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from app.config import settings

# 2. Engine — это "двигатель", который управляет пулом соединений с базой данных
engine = create_engine(settings.DATABASE_URL)

# 3. SessionLocal — это фабрика. Каждый раз, когда нам нужно поработать с БД,
# мы будем вызывать SessionLocal(), чтобы получить новую сессию (как одно соединение)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Base — это базовый класс для всех наших моделей.
# От него будут наследоваться все таблицы (например, Todo)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
