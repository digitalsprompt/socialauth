from django.urls import path

from .controllers import post_detail, post_like_detail, posts_collection

urlpatterns = [
    path("", posts_collection),
    path("<int:post_id>/", post_detail),
    path("<int:post_id>/likes/", post_like_detail),
]
