from django.db.models import QuerySet
from django.utils.dateparse import parse_datetime
from db.models import Order, Ticket
from django.contrib.auth import get_user_model
from django.db import transaction


def create_order(
        tickets: list[dict],
        username: str,
        date: str | None = None,
) -> Order:
    with transaction.atomic():
        user = get_user_model().objects.get(username=username)
        order = Order.objects.create(user=user)

        if date is not None:
            parsed_date = parse_datetime(date)
            if parsed_date is not None:
                Order.objects.filter(pk=order.pk).update(
                    created_at=parsed_date
                )
            order.refresh_from_db()

        for ticket_data in tickets:
            Ticket.objects.create(
                order=order,
                movie_session_id=ticket_data["movie_session"],
                row=ticket_data["row"],
                seat=ticket_data["seat"],
            )
        return order


def get_orders(username: str | None = None) -> QuerySet[Order]:
    queryset = Order.objects.all()
    if username is not None:
        queryset = queryset.filter(user__username=username)
    return queryset
