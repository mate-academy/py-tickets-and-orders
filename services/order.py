from datetime import datetime

from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import QuerySet

from db.models import Order, Ticket


User = get_user_model()


@transaction.atomic
def create_order(
    tickets: list[dict],
    username: str,
    date: datetime | str | None = None,
) -> Order:
    user = User.objects.get(username=username)

    if isinstance(date, str):
        date = datetime.strptime(date, "%Y-%m-%d %H:%M")

    order = Order.objects.create(user=user)

    if date is not None:
        Order.objects.filter(pk=order.pk).update(created_at=date)
        order.refresh_from_db()

    for ticket in tickets:
        Ticket.objects.create(
            order=order,
            row=ticket["row"],
            seat=ticket["seat"],
            movie_session_id=ticket["movie_session"],
        )

    return order


def get_orders(
        username: str | None = None
) -> QuerySet[Order]:
    orders = Order.objects.all()

    if username:
        return orders.filter(user__username=username)

    return orders
