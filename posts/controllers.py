from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Post
from .serializers import PostSerializer
from .services import create_post, toggle_like
from .pagination import CustomPagination

# create post
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_post_view(request):
    serializer = PostSerializer(data=request.data, context={'request': request})

    if serializer.is_valid():
        post = create_post(request.user, serializer.validated_data)
        return Response(
            PostSerializer(post, context={'request': request}).data,
            status=201
        )

    return Response(serializer.errors, status=400)


# get post
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_posts(request):
    location = request.GET.get('location')

    queryset = Post.objects.all().order_by('-created_at')

    if location:
        queryset = queryset.filter(location__iexact=location)

    paginator = CustomPagination()
    paginated_queryset = paginator.paginate_queryset(queryset, request)

    serializer = PostSerializer(
        paginated_queryset,
        many=True,
        context={'request': request}
    )

    return paginator.get_paginated_response(serializer.data)


# like and unlike
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    liked = toggle_like(request.user, post)

    return Response({
        "liked": liked,
        "likes_count": post.like_set.count()
    })


# delete post
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if post.user != request.user:
        return Response({"error": "Unauthorized"}, status=403)

    post.delete()
    return Response({"message": "Deleted"}, status=200)

# update post
@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if post.user != request.user:
        return Response({"error": "Unauthorized"}, status=403)

    serializer = PostSerializer(
        post,
        data=request.data,
        partial=True,
        context={'request': request}
    )

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=400)