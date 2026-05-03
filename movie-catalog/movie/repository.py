from .models import Movie
from .schemas import fields


class MovieRepository:
    async def list_movies(self) -> list[dict[str, object]]:
        return [row async for row in Movie.objects.values(*fields)]

    async def get_movie(self, movie_id: int) -> dict[str, object]:
        return await Movie.objects.values(*fields).aget(id=movie_id)

    async def create_movie(self, *, title: str, description: str) -> dict[str, object]:
        movie = await Movie.objects.acreate(title=title, description=description)
        return await Movie.objects.values(*fields).aget(pk=movie.pk)

    async def update_movie(
        self, movie_id: int, *, title: str, description: str
    ) -> dict[str, object]:
        await Movie.objects.filter(id=movie_id).aupdate(
            title=title, description=description
        )
        return await Movie.objects.values(*fields).aget(id=movie_id)

    async def delete_movie(self, movie_id: int) -> None:
        movie = await Movie.objects.aget(id=movie_id)
        await movie.adelete()


movie_repository = MovieRepository()
