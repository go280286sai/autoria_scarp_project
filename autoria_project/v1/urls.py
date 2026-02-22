"""
Module urls for Autoria Project.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'switches', views.GetGroupSwitch, basename='switches')
router.register(r'types', views.GetGroupTypes, basename='types')
router.register(r'years', views.GetGroupYears, basename='years')
router.register(r'names', views.GetGroupNames, basename='names')
router.register(r'year', views.GetGroupYear, basename='year')
router.register(r'name', views.GetGroupModelsName, basename='name')
router.register(r'city', views.GetGroupModelsCity, basename='city')

urlpatterns = [
    path('v1/', include(router.urls)),
]
