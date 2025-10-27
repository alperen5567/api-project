# HealthHub API

HealthHub, kullanıcıların sağlık verilerini yönetebildiği bir FastAPI projesidir. Proje, JWT tabanlı kimlik doğrulama ile kullanıcı kayıt/giriş işlemlerini ve günlük sağlık verilerinin saklanmasını sağlar.

## Kurulum

1. Gerekli paketleri yükleyin:
   ```bash
   pip install -r requirements.txt
   ```
2. `.env.example` dosyasını kopyalayarak `.env` oluşturun ve gizli anahtar ile veritabanı adresini güncelleyin:
   ```bash
   cp .env.example .env
   ```
3. Veritabanı tablolarını oluşturmak için Alembic migrasyonlarını çalıştırın:
   ```bash
   alembic upgrade head
   ```
4. Uygulamayı başlatın:
   ```bash
   uvicorn app.main:app --reload
   ```

API dökümantasyonu otomatik olarak `http://127.0.0.1:8000/docs` adresinde yayınlanır.

## Testler

Projede temel mutlu yolları ve hata senaryolarını kapsayan `pytest` testleri bulunur:

```bash
pytest
```

## Yapı

- `app/config.py`: Ortak ayarlar ve `.env` yüklemesi.
- `app/models.py`: SQLAlchemy modelleri.
- `app/schemas.py`: Pydantic şemaları ve doğrulama kuralları.
- `app/routes/`: Kullanıcı ve sağlık verisi uç noktaları.
- `app/crud.py`: Veri tabanı işlemleri.
- `tests/`: FastAPI uç noktalarına yönelik testler.

## Ek Notlar

- `BACKEND_CORS_ORIGINS` değeri, API'ye erişebilecek istemci adreslerini virgül ile ayırarak listeleyebileceğiniz bir ayardır.
