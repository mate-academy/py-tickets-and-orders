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
        username=username, password=password, **extra_fields
    )
