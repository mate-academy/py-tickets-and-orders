from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser


User = get_user_model()


def create_user(
    username: str,
    password: str,
    email: str | None = None,
    first_name: str | None = None,
    last_name: str | None = None,
) -> AbstractUser:
    user = get_user_model().objects.create_user(
        username=username,
        password=password
    )
    updated = False

    if email is not None:
        user.email = email
        updated = True
    if first_name is not None:
        user.first_name = first_name
        updated = True
    if last_name is not None:
        user.last_name = last_name
        updated = True
    if updated:
        user.save()

    return user


def get_user(user_id: int) -> AbstractUser:
    return get_user_model().objects.get(pk=user_id)


def update_user(
    user_id: int,
    username: str | None = None,
    password: str | None = None,
    email: str | None = None,
    first_name: str | None = None,
    last_name: str | None = None,
) -> AbstractUser:
    user = get_user(user_id)

    if username is not None:
        user.username = username
    if password is not None:
        user.set_password(password)
    if email is not None:
        user.email = email
    if first_name is not None:
        user.first_name = first_name
    if last_name is not None:
        user.last_name = last_name

    user.save()
    return user
