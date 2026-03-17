from typing import List

import msgspec
from django.forms.models import model_to_dict, fields_for_model
from django.db.models import Model
from dmr import Controller, Blueprint, Body, Path
from dmr.plugins.msgspec import MsgspecSerializer

from .schemas import GetMovieShema, PostMovieShema, fields, PathMovieIDShema
from .models import Movie


class ListMovieBlueprint(
    Blueprint[MsgspecSerializer],
):
    async def get(self) -> list[GetMovieShema]:
        movies_models = [movie async for movie in Movie.objects.values(*fields)]
        movies = msgspec.convert(movies_models, list[GetMovieShema])
        return movies


class DetailDeleteMovieBlueprint(
    Blueprint[MsgspecSerializer],
    Path[PathMovieIDShema],
):
    async def get(self) -> GetMovieShema:
        movie_model = await Movie.objects.values(*fields).aget(id=self.parsed_path.id)
        movie = msgspec.convert(movie_model, GetMovieShema)
        return movie

    async def delete(self) -> dict[str, str]:
        movie = await Movie.objects.aget(id=self.parsed_path.id)
        await movie.adelete()
        return {"success": "True", "message": "Deleted movie"}


class CreateMovieBlueprint(
    Blueprint[MsgspecSerializer],
    Body[PostMovieShema],
):
    async def post(self) -> dict[str, GetMovieShema | str]:
        movie = await Movie.objects.acreate(
            title=self.parsed_body.title,
            description=self.parsed_body.description,
        )
        await movie.asave()
        movie_model = GetMovieShema(
            id=movie.id,
            title=movie.title,
            description=movie.description,
            creation_date=movie.creation_date,
        )
        return {"status": "Success", "movie": movie_model}


class UpdateBlueprint(
    Blueprint[MsgspecSerializer],
    Body[PostMovieShema],
    Path[PathMovieIDShema],
):
    async def put(self) -> dict:
        await Movie.objects.filter(id=self.parsed_path.id).aupdate(
            title=self.parsed_body.title,
            description=self.parsed_body.description,
        )
        return {"status": "Success"}


class ListMovieController(Controller[MsgspecSerializer]):
    blueprints = [ListMovieBlueprint, CreateMovieBlueprint]


class DetailDeleteMovieController(Controller[MsgspecSerializer]):
    blueprints = [DetailDeleteMovieBlueprint]


class UpdateMovieController(Controller[MsgspecSerializer]):
    blueprints = [UpdateBlueprint]
