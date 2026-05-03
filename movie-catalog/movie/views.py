import msgspec
from dmr import Body, Controller, Path
from dmr.plugins.msgspec import MsgspecSerializer

from .repository import movie_repository
from .schemas import GetMovieShema, PathMovieIDShema, PostMovieShema


class ListMoviesController(Controller[MsgspecSerializer]):
    async def get(self) -> list[GetMovieShema]:
        rows = await movie_repository.list_movies()
        return msgspec.convert(rows, list[GetMovieShema])


class RetrieveMovieController(Controller[MsgspecSerializer]):
    async def get(self, parsed_path: Path[PathMovieIDShema]) -> GetMovieShema:
        row = await movie_repository.get_movie(parsed_path.id)
        return msgspec.convert(row, GetMovieShema)


class CreateMovieController(Controller[MsgspecSerializer]):
    async def post(self, parsed_body: Body[PostMovieShema]) -> GetMovieShema:
        row = await movie_repository.create_movie(
            title=parsed_body.title,
            description=parsed_body.description,
        )
        return msgspec.convert(row, GetMovieShema)


class UpdateMovieController(Controller[MsgspecSerializer]):
    async def put(
        self,
        parsed_body: Body[PostMovieShema],
        parsed_path: Path[PathMovieIDShema],
    ) -> GetMovieShema:
        row = await movie_repository.update_movie(
            parsed_path.id,
            title=parsed_body.title,
            description=parsed_body.description,
        )
        return msgspec.convert(row, GetMovieShema)

    async def patch(
        self,
        parsed_body: Body[PostMovieShema],
        parsed_path: Path[PathMovieIDShema],
    ) -> GetMovieShema:
        row = await movie_repository.update_movie(
            parsed_path.id,
            title=parsed_body.title,
            description=parsed_body.description,
        )
        return msgspec.convert(row, GetMovieShema)


class DeleteMovieController(Controller[MsgspecSerializer]):
    async def delete(self, parsed_path: Path[PathMovieIDShema]) -> dict[str, str]:
        await movie_repository.delete_movie(parsed_path.id)
        return {"message": "Deleted movie"}


class MovieListCreateController(ListMoviesController, CreateMovieController):
    pass


class MovieRetrieveUpdateDestroyController(
    RetrieveMovieController, UpdateMovieController, DeleteMovieController
):
    pass
