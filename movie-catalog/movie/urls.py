from django.urls import include
from dmr.openapi import build_schema
from dmr.openapi.views import OpenAPIJsonView, SwaggerView
from dmr.routing import Router, path

from .views import MovieController, MoviesController

router = Router(
    "api/",
    [
        path(
            "movies/",
            MoviesController.as_view(),
            name="movies",
        ),
        path(
            "movies/<int:id>/",
            MovieController.as_view(),
            name="movie",
        ),
    ],
)

schema = build_schema(router)

urlpatterns = [
    path("docs/openapi.json/", OpenAPIJsonView.as_view(schema), name="openapi"),
    path("docs/swagger/", SwaggerView.as_view(schema), name="swagger"),
    path(router.prefix, include((router.urls, "movie"), namespace="movie")),
]
