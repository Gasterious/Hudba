from django.urls import path
from . import views

path("hudebnici/<int:hudebnik_id>/pisne/nova/", views.pisen_nova, name="pisen_nova"),
path("hudebnici/<int:hudebnik_id>/pisne/<int:pk>/upravit/", views.pisen_upravit, name="pisen_upravit"),
