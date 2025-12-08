from django.contrib import admin
from django.urls import path
import strawberry.django.views
from core.schema import schema

urlpatterns = [
    path("admin/", admin.site.urls),
    path("graphql/", strawberry.django.views.GraphQLView.as_view(schema=schema)),
]
