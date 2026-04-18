from .models import Post, Like

def create_post(user,data):
    return Post.objects.create(user=user,content=data['content'],location=data['location'])

def toggle_like(user,post):
    like = Like.objects.filter(user=user,post=post).first()
    if like:
        like.delete()
        return False
    Like.objects.create(user=user,post=post)
    return True
