from datetime import date

import msgspec


class PathMovieIDShema(msgspec.Struct):
    id: int


class _BaseMovieShema(msgspec.Struct):
    title: str
    description: str


class GetMovieShema(_BaseMovieShema):
    id: int
    creation_date: date


class PostMovieShema(_BaseMovieShema):
    pass


fields = list(GetMovieShema.__struct_fields__)
