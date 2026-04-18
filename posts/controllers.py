from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Post
from .pagination import CustomPagination
from .serializers import PostSerializer
from .services import add_like, create_post, remove_like


def validation_error_response(serializer):
    return Response(
        {"error": "Validation failed.", "details": serializer.errors},
        status=400,
    )


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def posts_collection(request):
    if request.method == "GET":
        location = request.GET.get("location")

        queryset = Post.objects.all().order_by("-created_at")

        if location:
            cleaned_location = location.strip()
            if len(cleaned_location) < 2:
                return Response(
                    {"error": "Location filter must be at least 2 characters long."},
                    status=400,
                )
            queryset = queryset.filter(location__iexact=cleaned_location)

        paginator = CustomPagination()
        paginated_queryset = paginator.paginate_queryset(queryset, request)

        serializer = PostSerializer(
            paginated_queryset,
            many=True,
            context={"request": request},
        )

        return paginator.get_paginated_response(serializer.data)

    serializer = PostSerializer(data=request.data, context={"request": request})

    if not serializer.is_valid():
        return validation_error_response(serializer)

    post = create_post(request.user, serializer.validated_data)
    return Response(
        PostSerializer(post, context={"request": request}).data,
        status=201,
    )


@api_view(["GET", "PUT", "DELETE"])
@permission_classes([IsAuthenticated])
def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == "GET":
        return Response(PostSerializer(post, context={"request": request}).data)

    if post.user != request.user:
        message = "You can only edit your own posts."
        if request.method == "DELETE":
            message = "You can only delete your own posts."
        return Response({"error": message}, status=403)

    if request.method == "DELETE":
        post.delete()
        return Response(status=204)

    serializer = PostSerializer(
        post,
        data=request.data,
        partial=True,
        context={"request": request},
    )

    if not serializer.is_valid():
        return validation_error_response(serializer)

    serializer.save()
    return Response(serializer.data)


@api_view(["POST", "DELETE"])
@permission_classes([IsAuthenticated])
def post_like_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if request.method == "POST":
        _, created = add_like(request.user, post)
        status_code = 201 if created else 200
        return Response(
            {
                "liked": True,
                "likes_count": post.like_set.count(),
            },
            status=status_code,
        )

    removed = remove_like(request.user, post)
    if not removed:
        return Response({"error": "You have not liked this post."}, status=404)

    return Response(
        {
            "liked": False,
            "likes_count": post.like_set.count(),
        }
    )
