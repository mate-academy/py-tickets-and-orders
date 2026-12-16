from datetime import datetime

from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import QuerySet

from db.models import Order, Ticket, MovieSession


@transaction.atomic
def create_order(
    tickets: list[dict[str, int]],
    username: str,
    date: datetime | None = None,
) -> Order:
    user = get_user_model().objects.get(username=username)
    order = Order.objects.create(user=user)
    if date is not None:
        order.created_at = date
    order.save()
    Ticket.objects.bulk_create([
        Ticket(
            movie_session=MovieSession.objects.get(pk=ticket["movie_session"]),
            order=order,
            row=ticket["row"],
            seat=ticket["seat"]
        ) for ticket in tickets
    ])
    return order


def get_orders(username: str | None = None) -> QuerySet[Order]:
    orders = Order.objects.all()
    if username is not None:
        orders = orders.filter(user__username=username)
    return orders
