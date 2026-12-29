from django.urls import path
from . import views
urlpatterns = [
    path("", views.feed, name="feed"),
    path("register/", views.register, name="register"),
    path("post/create/", views.create_post, name="create_post"),
    path("post/<int:pk>/like/", views.like_post, name="like_post"),
    path("post/<int:pk>/comment/", views.add_comment, name="add_comment"),
    path("user/<str:username>/", views.profile, name="profile"),
    path("user/<str:username>/follow/", views.follow_user, name="follow_user"),
]
