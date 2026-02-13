from django.urls import path

from . import views

app_name = "accounts"

urlpatterns = [
    # Page routes (HTML)
    path("login/", views.login_page, name="login_page"),
    path("users/", views.user_list_page, name="user_list_page"),
    path("users/new/", views.user_form_page, name="user_create_page"),
    path("users/<int:user_id>/edit/", views.user_form_page, name="user_edit_page"),
    # API routes (encrypted JSON)
    path("api/login/", views.login_api, name="login_api"),
    path("api/logout/", views.logout_api, name="logout_api"),
    path("api/users/", views.user_list_api, name="user_list_api"),
    path("api/users/<int:user_id>/", views.user_detail_api, name="user_detail_api"),
    path("api/users/create/", views.user_create_api, name="user_create_api"),
    path("api/users/<int:user_id>/update/", views.user_update_api, name="user_update_api"),
    path("api/users/<int:user_id>/delete/", views.user_delete_api, name="user_delete_api"),
]
