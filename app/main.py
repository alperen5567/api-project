from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import get_settings
from .database import init_db
from .routes import user_routes, healthdata_routes

settings = get_settings()

app = FastAPI(
    title="HealthHub API",
    version="1.0.0",
    description="Basit bir sağlık takibi ve kullanıcı yönetimi servisi."
)

# CORS ayarları
cors_origins = settings.get_cors_origins()
if cors_origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


# Routerları bağla
app.include_router(user_routes.router)
app.include_router(healthdata_routes.router)


@app.on_event("startup")
def on_startup():
    init_db()


@app.get("/")
def root():
    return {"message": "Welcome to HealthHub API!"}
