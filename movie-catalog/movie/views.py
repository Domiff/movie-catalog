from typing import List

import msgspec
from dmr import Controller, Blueprint, Body, Path
from dmr.plugins.msgspec import MsgspecSerializer

from .schemas import GetMovieShema, PostMovieShema, fields, PathMovieIDShema
from .models import Movie


class ListMovieBlueprint(Blueprint[MsgspecSerializer]):
    async def get(self) -> list[GetMovieShema]:
        movies_models = [movie async for movie in Movie.objects.values(*fields)]
        movies = msgspec.convert(movies_models, list[GetMovieShema])
        return movies


class DetailMovieBlueprint(Blueprint[MsgspecSerializer], Path[int]):
    async def get(self) -> GetMovieShema:
        movie_model = await Movie.objects.values(*fields).aget(id=self.parsed_path)
        movie = msgspec.convert(movie_model, GetMovieShema)
        return movie


class ListMovieController(Controller[MsgspecSerializer]):
    summary = "List movies"
    description = "List all movies"
    async def get(self) -> list[GetMovieShema]:
        movies_models = [movie async for movie in Movie.objects.values(*fields)]
        movies = msgspec.convert(movies_models, list[GetMovieShema])
        return movies


class DetailMovieController(Controller[MsgspecSerializer], Path[PathMovieIDShema]):
    summary = "Detail movie"
    description = "Detail one movie"
    async def get(self) -> GetMovieShema:
        movie_model = await Movie.objects.values(*fields).aget(id=self.parsed_path.id)
        movie = msgspec.convert(movie_model, GetMovieShema)
        return movie
