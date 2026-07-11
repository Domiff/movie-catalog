from datetime import date

import msgspec


class MovieIDPathIn(msgspec.Struct):
    id: int


class MovieIn(msgspec.Struct):
    title: str
    description: str


class MovieOut(msgspec.Struct):
    id: int
    title: str
    description: str
    creation_date: date


class MessageOut(msgspec.Struct):
    message: str


fields = MovieOut.__struct_fields__
