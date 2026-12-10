from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import QuerySet

from db.models import Order, Ticket


def create_order(
        tickets: list[dict],
        username: str,
        date: str = None
) -> Order:
    user = get_user_model().objects.get(username=username)
    with transaction.atomic():
        order = Order.objects.create(user=user)
        if date is not None:
            Order.objects.filter(id=order.id).update(created_at=date)

        for ticket in tickets:
            Ticket.objects.create(
                row=ticket.get("row"),
                seat=ticket.get("seat"),
                order=order,
                movie_session_id=ticket.get("movie_session"),
            )
    return order


def get_orders(username: str = None) -> QuerySet[Order]:
    orders = Order.objects.all()
    if username is not None:
        orders = orders.filter(user__username=username)
    return orders
