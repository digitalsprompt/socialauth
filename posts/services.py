from .models import Like, Post


def create_post(user, data):
    return Post.objects.create(
        user=user,
        content=data["content"],
        location=data["location"],
    )


def add_like(user, post):
    like, created = Like.objects.get_or_create(user=user, post=post)
    return like, created


def remove_like(user, post):
    deleted_count, _ = Like.objects.filter(user=user, post=post).delete()
    return deleted_count > 0
