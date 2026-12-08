from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils.dateparse import parse_datetime

from db.models import MovieSession, Order, Ticket

User = get_user_model()


@transaction.atomic
def create_order(
    tickets: list[dict],
    username: str,
    date: str | None = None,
) -> Order:
    user = User.objects.get(username=username)
    order = Order.objects.create(user=user)

    if date is not None:
        parsed_date = parse_datetime(date) if isinstance(date, str) else date
        order.created_at = parsed_date or date
        order.save(update_fields=["created_at"])

    for ticket_data in tickets:
        movie_session = MovieSession.objects.get(
            pk=ticket_data["movie_session"]
        )
        Ticket.objects.create(
            order=order,
            movie_session=movie_session,
            row=ticket_data["row"],
            seat=ticket_data["seat"],
        )

    return order


def get_orders(username: str | None = None) -> list[Order]:
    if username is not None:
        user = User.objects.get(username=username)
        return list(Order.objects.filter(user=user).order_by("-created_at"))
    return list(Order.objects.all().order_by("-created_at"))
