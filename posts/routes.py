from django.urls import path
from .controllers import create_post_view, get_posts, like_post, delete_post, update_post

urlpatterns = [
    path('', get_posts),
    path('create/', create_post_view),
    path('like/<int:post_id>/', like_post),
    path('delete/<int:post_id>/', delete_post),
    path('update/<int:post_id>/', update_post),
]