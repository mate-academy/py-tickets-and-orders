from django.contrib.auth import get_user_model

from db.models import User


def create_user(
    username: str,
    password: str,
    email: str | None = None,
    first_name: str | None = None,
    last_name: str | None = None,
) -> User:
    """Create a user with hashed password and optional profile fields."""
    extra_fields = {
        field_name: value
        for field_name, value in (
            ("email", email),
            ("first_name", first_name),
            ("last_name", last_name),
        )
        if value is not None
    }
    return get_user_model().objects.create_user(
        username=username,
        password=password,
        **extra_fields,
    )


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
    for field_name, value in (
        ("username", username),
        ("email", email),
        ("first_name", first_name),
        ("last_name", last_name),
    ):
        if value is not None:
            setattr(user, field_name, value)
    if password is not None:
        user.set_password(password)
    user.save()
    return user
