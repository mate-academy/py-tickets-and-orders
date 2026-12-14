from datetime import datetime

from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import QuerySet
from django.utils import timezone

from db.models import Order, Ticket


@transaction.atomic
def create_order(tickets: list[dict],
                 username: str,
                 date: str | None = None) -> Order:
    user = get_user_model().objects.get(username=username)
    order_date = (
        datetime.strptime(date, "%Y-%m-%d %H:%M")
        if date is not None
        else timezone.now()
    )
    order = Order.objects.create(user=user, created_at=order_date)
    for ticket in tickets:
        Ticket.objects.create(
            order=order,
            movie_session_id=ticket["movie_session"],
            row=ticket["row"],
            seat=ticket["seat"],
        )
    return order


def get_orders(username: str | None = None) -> QuerySet[Order]:
    if username is not None:
        return Order.objects.filter(user__username=username)
    return Order.objects.all()
