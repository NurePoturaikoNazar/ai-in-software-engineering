"""Маршрути й перетворення результатів на HTTP-відповіді (docs/api-contract.md)."""

import json
from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Path, Request, Response
from fastapi.exceptions import RequestValidationError

from app import schemas
from app.services import Conflict, NotFound, RecordService, UnknownUser
from app.triage import TriageResponse

router = APIRouter()


def get_service(request: Request) -> RecordService:
    return request.app.state.service


Service = Annotated[RecordService, Depends(get_service)]
RecordId = Annotated[int, Path(ge=1, le=2**63 - 1)]


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/users")
def list_users(service: Service) -> list[schemas.User]:
    return service.users()


@router.post("/records", status_code=201)
def create_record(body: schemas.RecordCreate, service: Service) -> schemas.Record:
    return service.create(body.title, body.description, body.priority)


@router.get("/records")
def list_records(
    service: Service,
    status: schemas.Status | None = None,
    priority: schemas.Priority | None = None,
) -> list[schemas.Record]:
    return service.records(status, priority)


@router.get("/records/{record_id}")
def get_record(record_id: RecordId, service: Service) -> schemas.Record:
    return service.get(record_id)


@router.post("/records/{record_id}/comments", status_code=201)
def add_comment(
    record_id: RecordId, body: schemas.CommentCreate, service: Service
) -> schemas.Comment:
    return service.add_comment(record_id, body.author_id, body.text)


@router.get("/records/{record_id}/comments")
def list_comments(record_id: RecordId, service: Service) -> list[schemas.Comment]:
    return service.comments(record_id)


@router.patch("/records/{record_id}")
def edit_record(record_id: RecordId, body: schemas.RecordPatch, service: Service) -> schemas.Record:
    return service.edit(record_id, body.model_dump(exclude_unset=True))


@router.patch("/records/{record_id}/status")
def set_status(record_id: RecordId, body: schemas.StatusPatch, service: Service) -> schemas.Record:
    return service.set_status(record_id, body.status)


@router.post("/records/{record_id}/triage")
def triage_record(record_id: RecordId, service: Service) -> TriageResponse:
    return service.advise(record_id)


def error(status: int, detail) -> Response:
    # json.dumps екранує не-ASCII, тому некоректний Unicode у вході не зламає відповідь.
    return Response(json.dumps({"detail": detail}), status, media_type="application/json")


def install_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(RequestValidationError)
    def invalid_request(request: Request, exc: RequestValidationError) -> Response:
        # Значення з запиту у відповідь не повертаються: лише поле, причина й тип.
        return error(422, [{k: e[k] for k in ("loc", "msg", "type")} for e in exc.errors()])

    @app.exception_handler(NotFound)
    def not_found(request: Request, exc: NotFound) -> Response:
        return error(404, "Record not found")

    @app.exception_handler(UnknownUser)
    def unknown_user(request: Request, exc: UnknownUser) -> Response:
        problem = {"loc": ["body", exc.args[0]], "msg": "Unknown user", "type": "unknown_user"}
        return error(422, [problem])

    @app.exception_handler(Conflict)
    def conflict(request: Request, exc: Conflict) -> Response:
        return error(409, exc.args[0])
