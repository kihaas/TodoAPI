from sqlalchemy import Column, Integer, String, Boolean
from app.db.database import Base # Импортируем базовый класс, который создали выше

class Todo(Base):
    # __tablename__ указывает, как таблица будет называться в реальной базе данных
    __tablename__ = "todos"

    # Column описывает колонку. Integer, String — это типы данных SQLAlchemy
    id = Column(Integer, primary_key=True, index=True) # primary_key = главный ключ, index = ускорит поиск по ID
    title = Column(String, index=True, nullable=False) # nullable=False означает, что поле обязательно для заполнения
    description = Column(String, nullable=True)        # nullable=True означает, что поле может быть пустым (NULL)
    is_completed = Column(Boolean, default=False)      # default=False задаёт значение по умолчанию при создании