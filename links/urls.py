from django.urls import path

from . import views

urlpatterns = [
    path("<slug:slug>/", views.profile, name="profile"),
    path("go/<int:pk>/", views.link_redirect, name="link_redirect"),
]
