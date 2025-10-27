from functools import lru_cache
from pydantic import BaseSettings
from typing import List, Union


class Settings(BaseSettings):
    # Veritabanı bağlantısı
    database_url: str = "sqlite:///./healthhub.db"

    # JWT ayarları
    secret_key: str = "change-me-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 60  # 60 dk geçerli token

    # CORS ayarları (frontend originleri)
    backend_cors_origins: List[str] = []

    class Config:
        env_file = ".env"
        case_sensitive = True

    # Bu fonksiyon bazı projelerde string olarak gelen origin listesini parse eder
    def get_cors_origins(self) -> List[str]:
        if isinstance(self.backend_cors_origins, str):
            # "http://localhost:3000,http://localhost:5173" gibi şeyleri listeye çevir
            return [origin.strip() for origin in self.backend_cors_origins.split(",") if origin.strip()]
        return self.backend_cors_origins


@lru_cache()
def get_settings() -> Settings:
    return Settings()
