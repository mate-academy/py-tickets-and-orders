from django.contrib.auth import get_user_model

from db.models import User


def create_user(
    username: str,
    password: str,
    email: str = None,
    first_name: str = None,
    last_name: str = None,
) -> User:
    optional_fields = {
        "email": email,
        "first_name": first_name,
        "last_name": last_name,
    }
    user_fields = {
        field: value
        for field, value in optional_fields.items()
        if value is not None
    }
    return get_user_model().objects.create_user(
        username=username,
        password=password,
        **user_fields,
    )


def get_user(user_id: int) -> User:
    return get_user_model().objects.get(id=user_id)


def update_user(
    user_id: int,
    username: str = None,
    password: str = None,
    email: str = None,
    first_name: str = None,
    last_name: str = None,
) -> User:
    user = get_user(user_id)
    user_fields = {
        "username": username,
        "email": email,
        "first_name": first_name,
        "last_name": last_name,
    }
    for field, value in user_fields.items():
        if value is not None:
            setattr(user, field, value)
    if password is not None:
        user.set_password(password)
    user.save()
    return user
