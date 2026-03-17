from django.urls import include
from dmr.openapi import build_schema
from dmr.openapi.views import OpenAPIJsonView, SwaggerView
from dmr.routing import Router, path, compose_blueprints

from .views import (
    ListMovieController,
    DetailDeleteMovieController,
    ListMovieBlueprint,
    UpdateBlueprint,
    CreateMovieBlueprint,
    DetailDeleteMovieBlueprint,
    UpdateMovieController,
)

router = Router(
    "api/",
    [
        path("movies/", ListMovieController.as_view(), name="movies_list"),
        path(
            "movies/<int:id>",
            DetailDeleteMovieController.as_view(),
            name="movie_detail",
        ),
        path(
            "movies/update/<int:id>",
            UpdateMovieController.as_view(),
            name="movie_detail",
        ),
        # path(
        #     "movies/",
        #     compose_blueprints(ListMovieBlueprint).as_view(),
        #     name="movies_list",
        # ),
        # path(
        #     "movies/<int:id>",
        #     compose_blueprints(DetailMovieBlueprint).as_view(),
        #     name="movie_detail",
        # ),
    ],
)

schema = build_schema(router)

urlpatterns = [
    path("docs/openapi.json/", OpenAPIJsonView.as_view(schema), name="openapi"),
    path("docs/swagger/", SwaggerView.as_view(schema), name="swagger"),
    path(router.prefix, include((router.urls, "movie"), namespace="movie")),
]
