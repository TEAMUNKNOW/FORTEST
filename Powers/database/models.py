"""Typed database models."""
from __future__ import annotations
from datetime import datetime
from typing import Any, TypedDict

class UserDoc(TypedDict, total=False):
    _id: int; first_name: str; username: str | None; created_at: datetime; updated_at: datetime; afk: dict[str, Any] | None
class GroupDoc(TypedDict, total=False):
    _id: int; title: str; username: str | None; settings: dict[str, Any]; created_at: datetime; updated_at: datetime
