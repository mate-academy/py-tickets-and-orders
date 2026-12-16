from django.contrib.auth import get_user_model
from django.db import transaction

from db.models import Order, Ticket


@transaction.atomic
def create_order(tickets, username, date=None):
    user = get_user_model().objects.get(username=username)
    order = Order.objects.create(user=user)
    if date:
        # auto_now_add срабатывает только при создании, поэтому дату ставим после
        order.created_at = date
        order.save()
    for ticket in tickets:
        Ticket.objects.create(
            order=order,
            row=ticket["row"],
            seat=ticket["seat"],
            movie_session_id=ticket["movie_session"],
        )
    return order


def get_orders(username=None):
    queryset = Order.objects.all()
    if username:
        queryset = queryset.filter(user__username=username)
    return queryset
