from django.db.models import QuerySet
from django.db import transaction
from datetime import datetime

from db.models import User, Order, Ticket


@transaction.atomic
def create_order(
        tickets: list[dict],
        username: str,
        date: datetime | None = None
) -> Order:
    user = User.objects.get(username=username)

    order = Order.objects.create(user=user)

    if date is not None:
        order.created_at = date
        order.save(update_fields=["created_at"])

    for ticket in tickets:
        Ticket.objects.create(
            order=order,
            row=ticket["row"],
            seat=ticket["seat"],
            movie_session_id=ticket["movie_session"],
        )

    return order


def get_orders(username: str | None = None) -> QuerySet:
    orders = Order.objects.all()

    if username:
        return orders.filter(user__username=username)

    return orders
