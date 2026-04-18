from rest_framework import serializers
from .models import Post, Like

class PostSerializer(serializers.ModelSerializer):
    likes_count = serializers.SerializerMethodField()
    liked = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ['id','content','location','likes_count','liked','created_at']

    def get_likes_count(self,obj):
        return Like.objects.filter(post=obj).count()

    def get_liked(self,obj):
        request = self.context.get('request')
        if not request or request.user.is_anonymous:
            return False
        return Like.objects.filter(post=obj,user=request.user).exists()
