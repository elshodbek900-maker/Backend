from django.urls import path
from .views import qoshish, salom

urlpatterns = [
    path("qoshish/", qoshish),
    path('salom/', salom)
]