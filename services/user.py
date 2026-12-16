from django.contrib.auth import get_user_model


User = get_user_model()


def create_user(
        username: str,
        password: str,
        email: str = None,
        first_name: str = None,
        last_name: str = None,
) -> User:
    user = User.objects.create_user(
        username=username,
        password=password,
        email=email or "",
        first_name=first_name or "",
        last_name=last_name or "",
    )
    return user


def get_user(user_id: int) -> User:
    return User.objects.get(pk=user_id)


def update_user(
        user_id: int,
        username: str | None = None,
        password: str | None = None,
        email: str | None = None,
        first_name: str | None = None,
        last_name: str | None = None,
) -> None:
    user = get_user(user_id)
    arguments = {
        "username": username,
        "email": email,
        "first_name": first_name,
        "last_name": last_name,
    }

    for field, value in arguments.items():
        if value is not None:
            setattr(user, field, value)

    if password is not None:
        user.set_password(password)
    user.save()
