from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser


def create_user(
        username: str,
        password: str,
        email: str | None = None,
        first_name: str | None = None,
        last_name: str | None = None
) -> AbstractUser:
    extra_fields = {}
    if email is not None:
        extra_fields["email"] = email
    if first_name is not None:
        extra_fields["first_name"] = first_name
    if last_name is not None:
        extra_fields["last_name"] = last_name
    return get_user_model().objects.create_user(
        username=username,
        password=password,
        **extra_fields)


def get_user(user_id: int) -> AbstractUser:
    return get_user_model().objects.get(pk=user_id)


def update_user(user_id: int,
                username: str | None = None,
                password: str | None = None,
                email: str | None = None,
                first_name: str | None = None,
                last_name: str | None = None
                ) -> AbstractUser:
    user = get_user_model().objects.get(pk=user_id)
    data_dict = {"username": username,
                 "email": email,
                 "first_name": first_name,
                 "last_name": last_name}
    for data_name, value in data_dict.items():
        if value is not None:
            setattr(user, data_name, value)
    if password is not None:
        user.set_password(password)
    user.save()
    return user
