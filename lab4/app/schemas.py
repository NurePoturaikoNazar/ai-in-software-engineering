"""Форма входу та відповіді (docs/requirements.md §5)."""

from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, StringConstraints, model_validator

Status = Literal["NEW", "IN_PROGRESS", "RESOLVED"]
Priority = Literal["low", "medium", "high"]
Title = Annotated[str, StringConstraints(strip_whitespace=True, min_length=3, max_length=120)]
Description = Annotated[str, StringConstraints(max_length=2000)]


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class RecordCreate(Input):
    title: Title
    description: Description = ""
    priority: Priority = "medium"


class RecordPatch(Input):
    """None за замовчуванням означає «не передано»; явний null дозволено лише для assignee_id."""

    title: Title = None
    description: Description = None
    priority: Priority = None
    assignee_id: int | None = None

    @model_validator(mode="after")
    def not_empty(self):
        if not self.model_fields_set:
            raise ValueError("at least one field is required")
        return self


class StatusPatch(Input):
    status: Status


class CommentCreate(Input):
    author_id: int
    text: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=1000)]


class User(BaseModel):
    id: int
    name: str


class Record(BaseModel):
    id: int
    title: str
    description: str
    status: Status
    priority: Priority
    assignee_id: int | None
    created_at: str


class Comment(BaseModel):
    id: int
    record_id: int
    author_id: int
    text: str
    created_at: str
