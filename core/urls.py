"""Маршруты приложения core (пункт 5.2 лабораторной)."""

from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("medicines/", views.MedicineListView.as_view(), name="medicine-list"),
    path("medicines/add/", views.MedicineCreateView.as_view(), name="medicine-add"),
    path("medicines/<int:pk>/", views.MedicineDetailView.as_view(), name="medicine-detail"),
]
