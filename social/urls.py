from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path("", views.feed_view, name="feed"),
    path("register/", views.register_view, name="register"),
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="social/login.html"),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("profile/edit/", views.edit_profile_view, name="edit_profile"),
    path("profile/<str:username>/", views.profile_view, name="profile"),
    path("posts/create/", views.create_post_view, name="create_post"),
    path("posts/<int:post_id>/comment/", views.add_comment_view, name="add_comment"),
    path("posts/<int:post_id>/like/", views.toggle_like_view, name="toggle_like"),
    path("follow/<str:username>/", views.toggle_follow_view, name="toggle_follow"),
]
