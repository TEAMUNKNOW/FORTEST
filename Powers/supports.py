"""Shared constants and small helpers."""
from __future__ import annotations
from enum import StrEnum

class ChatType(StrEnum):
    PRIVATE = "private"
    GROUP = "group"
    SUPERGROUP = "supergroup"
    CHANNEL = "channel"

DEFAULT_PERMISSIONS = {
    "can_delete_messages": False,
    "can_restrict_members": False,
    "can_promote_members": False,
    "can_change_info": False,
    "can_invite_users": False,
    "can_pin_messages": False,
}

def mention(user_id: int, name: str) -> str:
    safe = (name or "user").replace("[", "").replace("]", "")
    return f"[{safe}](tg://user?id={user_id})"
