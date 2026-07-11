import msgspec
from dmr import Body, Controller, Path
from dmr.plugins.msgspec import MsgspecSerializer

from .repository import movie_repository
from .schemas import MessageOut, MovieIDPathIn, MovieIn, MovieOut


class MoviesController(Controller[MsgspecSerializer]):
    async def get(self) -> list[MovieOut]:
        rows = await movie_repository.list_movies()
        return msgspec.convert(rows, list[MovieOut])

    async def post(self, parsed_body: Body[MovieIn]) -> MovieOut:
        row = await movie_repository.create_movie(
            title=parsed_body.title,
            description=parsed_body.description,
        )
        return msgspec.convert(row, MovieOut)


class MovieController(Controller[MsgspecSerializer]):
    async def get(self, parsed_path: Path[MovieIDPathIn]) -> MovieOut:
        row = await movie_repository.get_movie(parsed_path.id)
        return msgspec.convert(row, MovieOut)

    async def put(
        self,
        parsed_body: Body[MovieIn],
        parsed_path: Path[MovieIDPathIn],
    ) -> MovieOut:
        row = await movie_repository.update_movie(
            parsed_path.id,
            title=parsed_body.title,
            description=parsed_body.description,
        )
        return msgspec.convert(row, MovieOut)

    async def patch(
        self,
        parsed_body: Body[MovieIn],
        parsed_path: Path[MovieIDPathIn],
    ) -> MovieOut:
        row = await movie_repository.update_movie(
            parsed_path.id,
            title=parsed_body.title,
            description=parsed_body.description,
        )
        return msgspec.convert(row, MovieOut)

    async def delete(self, parsed_path: Path[MovieIDPathIn]) -> MessageOut:
        await movie_repository.delete_movie(parsed_path.id)
        return MessageOut(message="Deleted movie")
