from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser


def create_user(
        username: str,
        password: str,
        email: str = "",
        first_name: str = "",
        last_name: str = "",
) -> AbstractUser:
    user = get_user_model().objects.create_user(
        username=username,
        password=password,
        email=email,
        first_name=first_name,
        last_name=last_name
    )
    return user


def get_user(user_id: int) -> AbstractUser:
    return get_user_model().objects.get(id=user_id)


def update_user(
        user_id: int,
        username: str = None,
        password: str = None,
        email: str = None,
        first_name: str = None,
        last_name: str = None
) -> None:
    kwargs = locals()
    kwargs.pop("user_id")
    kwargs.pop("password")
    user = get_user_model().objects.get(id=user_id)
    for field, value in kwargs.items():
        if value is not None:
            setattr(user, field, value)
    if password is not None:
        user.set_password(password)
    user.save()
