"""Корневая маршрутизация проекта (пункт 5.2 лабораторной).

Здесь только две записи: админка и подключение маршрутов приложения core
через include(). Всё, что относится к предметной области, живёт в core/urls.py.
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
]
