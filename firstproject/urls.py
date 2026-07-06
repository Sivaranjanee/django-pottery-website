from django.urls import path
from . import views
urlpatterns = [
    path("", views.index, name="index" ),
    path("register", views.register, name="register"),
    path("new_url", views.new_url_view, name="new_url" ),
    path("old_url", views.old_url_redirect, name="old_url" ),
    path("products/", views.pro, name="products"),
    path('subscribe/', views.subscribe, name='subscribe'),
    path("event", views.events, name="event"),
]