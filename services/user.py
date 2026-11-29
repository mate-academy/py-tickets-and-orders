from django.contrib.auth import get_user_model


def create_user(
    username: str,
    password: str,
    email: str = None,
    first_name: str = None,
    last_name: str = None,
):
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
        **extra_fields,
    )
