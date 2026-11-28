from typing import Any

from django.conf import settings
from django.contrib.auth.models import AbstractUser
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


class User(AbstractUser):
    pass


class Genre(models.Model):
    name = models.CharField(max_length=255, unique=True)

    def __str__(self) -> str:
        return self.name


class Actor(models.Model):
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)

    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}"


class Movie(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    actors = models.ManyToManyField(Actor, related_name="movies")
    genres = models.ManyToManyField(Genre, related_name="movies")

    class Meta:
        indexes = [
            models.Index(fields=["title"]),
        ]

    def __str__(self) -> str:
        return self.title


class CinemaHall(models.Model):
    name = models.CharField(max_length=255)
    rows = models.IntegerField()
    seats_in_row = models.IntegerField()

    def __str__(self) -> str:
        return self.name

    @property
    def capacity(self) -> int:
        return self.rows * self.seats_in_row


class MovieSession(models.Model):
    show_time = models.DateTimeField()
    cinema_hall = models.ForeignKey(
        CinemaHall,
        on_delete=models.CASCADE,
        related_name="movie_sessions",
    )
    movie = models.ForeignKey(
        Movie,
        on_delete=models.CASCADE,
        related_name="movie_sessions",
    )

    def __str__(self) -> str:
        show_time = self.show_time
        if timezone.is_aware(show_time):
            show_time = timezone.localtime(show_time)
        return (
            f"{self.movie.title} "
            f"{show_time.strftime('%Y-%m-%d %H:%M:%S')}"
        )


class Order(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="orders",
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        created = self.created_at
        if timezone.is_aware(created):
            created = timezone.localtime(created)
        return created.strftime("%Y-%m-%d %H:%M:%S")


class Ticket(models.Model):
    movie_session = models.ForeignKey(
        MovieSession,
        on_delete=models.CASCADE,
        related_name="tickets",
    )
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="tickets",
    )
    row = models.IntegerField()
    seat = models.IntegerField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["row", "seat", "movie_session"],
                name="unique_ticket_seat_session",
            )
        ]

    def __str__(self) -> str:
        show_time = self.movie_session.show_time
        if timezone.is_aware(show_time):
            show_time = timezone.localtime(show_time)
        return (
            f"{self.movie_session.movie.title} "
            f"{show_time.strftime('%Y-%m-%d %H:%M:%S')} "
            f"(row: {self.row}, seat: {self.seat})"
        )

    def clean(self) -> None:
        errors = {}
        cinema_hall = self.movie_session.cinema_hall

        if not (1 <= self.row <= cinema_hall.rows):
            errors["row"] = [
                f"row number must be in available range: "
                f"(1, rows): (1, {cinema_hall.rows})"
            ]

        if not (1 <= self.seat <= cinema_hall.seats_in_row):
            errors["seat"] = [
                f"seat number must be in available range: "
                f"(1, seats_in_row): (1, {cinema_hall.seats_in_row})"
            ]

        if errors:
            raise ValidationError(errors)

    def save(
            self: Any,
            *args: Any,
            **kwargs: Any,
    ) -> None:
        self.full_clean()
        super().save(*args, **kwargs)
