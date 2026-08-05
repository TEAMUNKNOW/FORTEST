"""Database repositories exported for plugins."""
from Powers.database.base import close_db, get_db
from Powers.database.models import AFK, Blacklist, Captcha, Filters, Greetings, Groups, Notes, Settings, Users, Warns

users = Users()
groups = Groups()
warns = Warns()
filters = Filters()
greetings = Greetings()
afk = AFK()
captcha = Captcha()
blacklist = Blacklist()
notes = Notes()
settings = Settings()

repositories = [users, groups, warns, filters, greetings, afk, captcha, blacklist, notes, settings]


async def ensure_indexes() -> None:
    """Create indexes for all repositories."""
    for repo in repositories:
        await repo.ensure_indexes()


__all__ = [
    "get_db", "close_db", "ensure_indexes", "users", "groups", "warns", "filters", "greetings",
    "afk", "captcha", "blacklist", "notes", "settings",
]
