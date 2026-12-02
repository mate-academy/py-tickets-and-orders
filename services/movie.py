from django.db import transaction
from django.db.models import QuerySet

from db.models import Movie


def get_movies(
    genres_ids: list[int] | None = None,
    actors_ids: list[int] | None = None,
    title: str | None = None
) -> QuerySet:
    queryset = Movie.objects.all()

    if genres_ids:
        queryset = queryset.filter(genres__id__in=genres_ids)

    if actors_ids:
        queryset = queryset.filter(actors__id__in=actors_ids)

    if title:
        queryset = queryset.filter(title__icontains=title)
    return queryset


def get_movie_by_id(movie_id: int) -> Movie:
    return Movie.objects.get(id=movie_id)


def create_movie(
    movie_title: str,
    movie_description: str,
    genres_ids: list[int] | None = None,
    actors_ids: list[int] | None = None,
) -> Movie:
    parsed_genres_ids = (
        [int(genre_id) for genre_id in genres_ids]
        if genres_ids is not None
        else None
    )
    parsed_actors_ids = (
        [int(actor_id) for actor_id in actors_ids]
        if actors_ids is not None
        else None
    )

    with transaction.atomic():
        movie = Movie.objects.create(
            title=movie_title,
            description=movie_description,
        )

        if parsed_genres_ids is not None:
            movie.genres.set(parsed_genres_ids)

        if parsed_actors_ids is not None:
            movie.actors.set(parsed_actors_ids)

        return movie
