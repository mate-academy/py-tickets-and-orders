from django.db import transaction
from django.db.models import QuerySet

from db.models import Order
from db.models import User
from db.models import Ticket


def create_order(
        tickets: list,
        username: str,
        date: str = None,
) -> None:
    with transaction.atomic():
        user = User.objects.get(username=username)
        order = Order(user=user)
        order.save()

        if date is not None:
            order.created_at = date
            order.save()

        for ticket in tickets:
            Ticket.objects.create(
                order=order,
                row=ticket["row"],
                seat=ticket["seat"],
                movie_session_id=ticket["movie_session"]
            )


def get_orders(username: str = None) -> QuerySet:
    query_set = Order.objects.all()
    if username is not None:
        query_set = query_set.filter(user__username=username)

    return query_set
