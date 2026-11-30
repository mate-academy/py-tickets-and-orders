from datetime import datetime

from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import QuerySet
from django.utils.dateparse import parse_datetime

from db.models import Order, Ticket


@transaction.atomic
def create_order(
    tickets: list[dict[str, int]],
    username: str,
    date: str | datetime = None,
) -> Order:
    user = get_user_model().objects.get(username=username)
    order = Order.objects.create(user=user)
    if date is not None:
        created_at = (
            date if isinstance(date, datetime) else parse_datetime(date)
        )
        if created_at is None and isinstance(date, str):
            try:
                created_at = datetime.strptime(date, "%Y-%m-%d %H:%M")
            except ValueError:
                pass
        if created_at is None:
            raise ValueError("date must be a valid datetime")
        Order.objects.filter(pk=order.pk).update(created_at=created_at)
        order.created_at = created_at
    for ticket_data in tickets:
        Ticket.objects.create(
            order=order,
            movie_session_id=ticket_data["movie_session"],
            row=ticket_data["row"],
            seat=ticket_data["seat"],
        )
    return order


def get_orders(username: str = None) -> QuerySet[Order]:
    orders = Order.objects.all()
    if username is not None:
        orders = orders.filter(user__username=username)
    return orders
