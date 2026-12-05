from django.contrib.auth import get_user_model

from db.models import User


def create_user(
    username: str,
    password: str,
    email: str = None,
    first_name: str = None,
    last_name: str = None,
) -> User:
    extra_fields = {
        field: value for field, value in {
            "email": email,
            "first_name": first_name,
            "last_name": last_name,
        }.items()
        if value is not None
    }

    return get_user_model().objects.create_user(
        username=username,
        password=password,
        **extra_fields
    )


def get_user(
        user_id: int,
) -> User:
    return get_user_model().objects.get(pk=user_id)


def update_user(
        user_id: int,
        username: str = None,
        password: str = None,
        email: str = None,
        first_name: str = None,
        last_name: str = None
) -> None:
    user = get_user(user_id)

    if password is not None:
        user.set_password(password)
    if username is not None:
        user.username = username
    if email is not None:
        user.email = email
    if first_name is not None:
        user.first_name = first_name
    if last_name is not None:
        user.last_name = last_name
    user.save()
