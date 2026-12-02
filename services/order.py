from datetime import datetime
from django.conf import settings
from django.contrib.auth import get_user_model
from django.db import transaction
from django.db.models import QuerySet
from django.utils import timezone

from db.models import Order, Ticket


User = get_user_model()


def _parse_order_date(date: datetime | str) -> datetime:
    if isinstance(date, datetime):
        parsed_date = date
    else:
        parsed_date = datetime.strptime(date, "%Y-%m-%d %H:%M")
    if settings.USE_TZ:
        if timezone.is_naive(parsed_date):
            return timezone.make_aware(parsed_date)
        return parsed_date

    if timezone.is_aware(parsed_date):
        return timezone.make_naive(parsed_date)

    return parsed_date


def create_order(
    tickets: list[dict[str, int]],
    username: str,
    date: datetime | str | None = None,
) -> Order:
    with transaction.atomic():
        user = User.objects.get(username=username)
        order = Order.objects.create(user=user)

        if date is not None:
            order.created_at = _parse_order_date(date)
            order.save(update_fields=["created_at"])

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
