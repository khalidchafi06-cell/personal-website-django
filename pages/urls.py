from django.urls import path
from .views import home_page_view, about_page_view

urlpatterns = [
    path("", home_page_view),          # Route pour l'accueil
    path("about/", about_page_view),   # Route pour la page About
]