from rest_framework import serializers

from .models import Like, Post


class PostSerializer(serializers.ModelSerializer):
    content = serializers.CharField(max_length=500, trim_whitespace=True)
    location = serializers.CharField(max_length=100, trim_whitespace=True)
    likes_count = serializers.SerializerMethodField()
    liked = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = ["id", "content", "location", "likes_count", "liked", "created_at"]

    def validate_content(self, value):
        content = value.strip()

        if len(content) < 3:
            raise serializers.ValidationError(
                "Content must be at least 3 characters long."
            )

        return content

    def validate_location(self, value):
        location = value.strip()

        if len(location) < 2:
            raise serializers.ValidationError(
                "Location must be at least 2 characters long."
            )

        return location

    def get_likes_count(self, obj):
        return Like.objects.filter(post=obj).count()

    def get_liked(self, obj):
        request = self.context.get("request")
        if not request or request.user.is_anonymous:
            return False
        return Like.objects.filter(post=obj, user=request.user).exists()
