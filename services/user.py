from db.models import User


def get_user(user_id: int) -> User:
    return User.objects.get(id=user_id)


def create_user(
    username: str,
    password: str,
    email: str = None,
    first_name: str = None,
    last_name: str = None,
) -> User:
    return User.objects.create_user(
        username=username,
        password=password,
        email=email or "",
        first_name=first_name or "",
        last_name=last_name or "",
    )


def update_user(
    user_id: int,
    username: str = None,
    password: str = None,
    email: str = None,
    first_name: str = None,
    last_name: str = None,
) -> User:
    user = User.objects.get(id=user_id)

    fields = {
        "username": username,
        "email": email,
        "first_name": first_name,
        "last_name": last_name,
    }
    for name, value in fields.items():
        if value is not None:
            setattr(user, name, value)

    if password is not None:
        user.set_password(password)

    user.save()
    return user
