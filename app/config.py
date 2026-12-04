from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Pydantic автоматически прочитает эти значения из файла .env
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: str = "5432"

    # Свойство, которое динамически собирает строку подключения
    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

# Создаем единственный экземпляр настроек для всего приложения
settings = Settings()