
from datetime import datetime

from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import QuerySet

from db.models import Order, Ticket, MovieSession


@transaction.atomic
def create_order(
    tickets: list[dict],
    username: str,
    date: str | None = None,
) -> None:
    user_model = get_user_model()
    user = user_model.objects.get(username=username)

    if date:
        created_at = datetime.strptime(
            date,
            "%Y-%m-%d %H:%M",
        )

        new_order = Order.objects.create(user=user)
        new_order.created_at = created_at
        new_order.save(update_fields=["created_at"])
    else:
        new_order = Order.objects.create(user=user)

    for ticket in tickets:
        movie_session = MovieSession.objects.get(
            id=ticket["movie_session"]
        )

        Ticket.objects.create(
            movie_session=movie_session,
            row=ticket["row"],
            seat=ticket["seat"],
            order=new_order,
        )


def get_orders(
    username: str = None,
) -> QuerySet[Order]:
    orders = Order.objects.all()

    if username is None:
        return orders

    return orders.filter(user__username=username)
