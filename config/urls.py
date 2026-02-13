from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", lambda r: redirect("accounts:login_page")),
    path("", include("accounts.urls")),
]
