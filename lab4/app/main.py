"""Фабрика застосунку: шлях до бази передається явно, тести дають тимчасовий файл."""

from pathlib import Path

from fastapi import FastAPI

from app.database import init_db
from app.routes import install_error_handlers, router
from app.services import RecordService
from app.triage import Triage, triage_from_env


def create_app(db_path: str | Path = "data/app.db", triage: Triage | None = None) -> FastAPI:
    path = Path(db_path)
    init_db(path)
    app = FastAPI(title="Shelter Care Log")
    app.state.service = RecordService(path, triage or triage_from_env())
    app.include_router(router)
    install_error_handlers(app)
    return app
