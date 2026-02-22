from django.urls import path
from . import views

urlpatterns = [
    path('', views.AutoriaView.as_view(), name="main")
]
