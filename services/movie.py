from django.db import transaction
from django.db.models import QuerySet

from db.models import Movie


def get_movies(
    genres_ids: list[int] | None = None,
    actors_ids: list[int] | None = None,
    title: str | None = None,
) -> QuerySet[Movie]:
    queryset = Movie.objects.all()

    if genres_ids is not None:
        queryset = queryset.filter(genres__id__in=genres_ids)
    if actors_ids is not None:
        queryset = queryset.filter(actors__id__in=actors_ids)
    if title is not None:
        queryset = queryset.filter(title__icontains=title)

    return queryset.order_by("id").distinct()


@transaction.atomic
def create_movie(
    movie_title: str,
    movie_description: str,
    genres_ids: list[int] | None = None,
    actors_ids: list[int] | None = None,
) -> Movie:
    parsed_genres = [
        int(genre_id) for genre_id in genres_ids
    ] if genres_ids else []
    parsed_actors = [
        int(actor_id) for actor_id in actors_ids
    ] if actors_ids else []

    movie = Movie.objects.create(
        title=movie_title,
        description=movie_description,
    )
    if parsed_genres:
        movie.genres.set(parsed_genres)
    if parsed_actors:
        movie.actors.set(parsed_actors)
    return movie


def get_movie_by_id(movie_id: int) -> Movie:
    return Movie.objects.get(id=movie_id)
