from django.urls import include
from dmr.openapi import build_schema
from dmr.openapi.views import OpenAPIJsonView, SwaggerView
from dmr.routing import Router, path

from .views import ListMovieController, DetailMovieController


router = Router(
    'api/',
    [
        path('movies/', ListMovieController.as_view(), name='movies_list'),
        path('movies/<int:id>', DetailMovieController.as_view(), name='movie_detail'),
    ],
)

schema = build_schema(router)

urlpatterns = [
    path('docs/openapi.json/', OpenAPIJsonView.as_view(schema), name='openapi'),
    path('docs/swagger/', SwaggerView.as_view(schema), name='swagger'),
    path(router.prefix, include((router.urls, 'movie'), namespace='movie')),
]
# import secrets
# import sys
# import uuid
#
# import msgspec
# from django.conf import settings
# from django.core.management import execute_from_command_line
# from django.urls import include
#
# from dmr import Body, Controller, Blueprint
# from dmr.openapi import build_schema
# from dmr.openapi.views import OpenAPIJsonView, SwaggerView
# from dmr.plugins.msgspec import MsgspecSerializer
# from dmr.routing import Router, path
#
# if not settings.configured:
#     settings.configure(
#         ROOT_URLCONF=__name__,
#         ALLOWED_HOSTS='*',
#         DEBUG=True,
#         INSTALLED_APPS=['dmr', 'django.contrib.staticfiles'],
#         STATIC_URL='/static/',
#         STATICFILES_FINDERS=[
#             'django.contrib.staticfiles.finders.AppDirectoriesFinder',
#         ],
#         TEMPLATES=[
#             {
#                 'APP_DIRS': True,
#                 'BACKEND': 'django.template.backends.django.DjangoTemplates',
#             },
#         ],
#         # Secret key for tests, will be new on each run,
#         # in production it must be the same token, kept in secret:
#         SECRET_KEY=secrets.token_hex(),
#     )
#
#
# class UserBlueprint(Blueprint[MsgspecSerializer]):
#     async def get(self) -> dict[str, str]:
#         return {"status": "ok"}
#
# class UserController(
#     Controller[MsgspecSerializer],
# ):
#     blueprint = UserBlueprint
#
# router = Router(
#     'api/',
#     [
#         path('user/', UserController.as_view(), name='users'),
#     ],
# )
# schema = build_schema(router)
#
# urlpatterns = [
#     path(router.prefix, include((router.urls, 'your_app'), namespace='api')),
#     path('docs/openapi.json/', OpenAPIJsonView.as_view(schema), name='openapi'),
#     path('docs/swagger/', SwaggerView.as_view(schema), name='swagger'),
# ]
#
# if __name__ == '__main__':
#     # Use `python THIS_FILE_NAME.py runserver` to run the example.
#     # Then visit `http://localhost:8000/docs/swagger` to view the docs.
#     execute_from_command_line(sys.argv)