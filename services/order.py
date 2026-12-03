from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import QuerySet

from db.models import Order, Ticket


@transaction.atomic
def create_order(
    tickets: list[dict[str, int]],
    username: str,
    date: str | None = None,
) -> Order:
    """Create an order and its tickets atomically for a user."""
    user = get_user_model().objects.get(username=username)
    order = Order.objects.create(user=user)
    if date:
        Order.objects.filter(pk=order.pk).update(created_at=date)
        order.refresh_from_db()

    for ticket_data in tickets:
        Ticket.objects.create(
            movie_session_id=ticket_data["movie_session"],
            order=order,
            row=ticket_data["row"],
            seat=ticket_data["seat"],
        )

    return order


def get_orders(username: str | None = None) -> QuerySet[Order]:
    """Return orders, optionally filtered by username."""
    orders = Order.objects.all()
    if username:
        orders = orders.filter(user__username=username)
    return orders
