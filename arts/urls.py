from django.urls import path
from .views import artwork_list_create

urlpatterns = [
    path('artworks/', artwork_list_create),
]

