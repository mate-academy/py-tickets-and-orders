from django.contrib.auth import get_user_model

from db.models import User


def _apply_user_fields(
    user: User,
    fields: dict[str, str | None],
) -> bool:
    """Assign non-None profile fields onto a user instance."""
    updated = False
    for field_name, value in fields.items():
        if value is not None:
            setattr(user, field_name, value)
            updated = True
    return updated


def create_user(
    username: str,
    password: str,
    email: str | None = None,
    first_name: str | None = None,
    last_name: str | None = None,
) -> User:
    """Create a user with hashed password and optional profile fields."""
    user = get_user_model().objects.create_user(
        username=username,
        password=password,
    )
    fields = {
        "email": email,
        "first_name": first_name,
        "last_name": last_name,
    }
    if _apply_user_fields(user, fields):
        user.save()
    return user


def get_user(user_id: int) -> User:
    """Return user with the given primary key."""
    return get_user_model().objects.get(pk=user_id)


def update_user(
    user_id: int,
    username: str | None = None,
    password: str | None = None,
    email: str | None = None,
    first_name: str | None = None,
    last_name: str | None = None,
) -> User:
    """Update provided profile fields and password for a user."""
    user = get_user(user_id)
    fields = {
        "username": username,
        "email": email,
        "first_name": first_name,
        "last_name": last_name,
    }
    _apply_user_fields(user, fields)
    if password:
        user.set_password(password)
    user.save()
    return user
