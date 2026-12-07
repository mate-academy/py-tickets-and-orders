from django.contrib.auth import get_user_model


def create_user(
    username: str,
    password: str,
    email: str = None,
    first_name: str = None,
    last_name: str = None,
) -> get_user_model():
    extra_fields = {
        field: value
        for field, value in (
            ("email", email),
            ("first_name", first_name),
            ("last_name", last_name),
        )
        if value is not None
    }
    return get_user_model().objects.create_user(
        username=username,
        password=password,
        **extra_fields
    )


def get_user(user_id: int) -> get_user_model():
    return get_user_model().objects.get(id=user_id)


def update_user(
    user_id: int,
    username: str = None,
    password: str = None,
    email: str = None,
    first_name: str = None,
    last_name: str = None,
) -> get_user_model():
    user = get_user(user_id)

    for field, value in (
        ("username", username),
        ("email", email),
        ("first_name", first_name),
        ("last_name", last_name),
    ):
        if value is not None:
            setattr(user, field, value)

    if password is not None:
        user.set_password(password)

    user.save()
    return user
