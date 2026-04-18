from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Post


class PostApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="poster",
            email="poster@example.com",
            password="StrongPass123!",
        )
        self.other_user = User.objects.create_user(
            username="otheruser",
            email="other@example.com",
            password="StrongPass123!",
        )

    def authenticate(self, user=None):
        self.client.force_authenticate(user or self.user)

    def test_create_post_rejects_blank_content(self):
        self.authenticate()

        response = self.client.post(
            "/posts/",
            {"content": "   ", "location": "Lagos"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data["error"], "Validation failed.")
        self.assertIn("content", response.data["details"])

    def test_create_post_requires_authentication(self):
        response = self.client.post(
            "/posts/",
            {"content": "Hello world", "location": "Lagos"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_get_posts_rejects_short_location_filter(self):
        self.authenticate()

        response = self.client.get("/posts/?location=L")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            response.data["error"],
            "Location filter must be at least 2 characters long.",
        )

    def test_get_single_post_returns_post_data(self):
        post = Post.objects.create(
            user=self.user,
            content="Original content",
            location="Lagos",
        )
        self.authenticate()

        response = self.client.get(f"/posts/{post.id}/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["id"], post.id)
        self.assertEqual(response.data["content"], "Original content")

    def test_update_post_rejects_non_owner(self):
        post = Post.objects.create(
            user=self.other_user,
            content="Original content",
            location="Abuja",
        )
        self.authenticate()

        response = self.client.put(
            f"/posts/{post.id}/",
            {"content": "Updated content", "location": "Abuja"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data["error"], "You can only edit your own posts.")

    def test_delete_post_rejects_non_owner(self):
        post = Post.objects.create(
            user=self.other_user,
            content="Original content",
            location="Abuja",
        )
        self.authenticate()

        response = self.client.delete(f"/posts/{post.id}/")

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response.data["error"], "You can only delete your own posts.")

    def test_like_post_uses_nested_likes_route(self):
        post = Post.objects.create(
            user=self.other_user,
            content="Original content",
            location="Abuja",
        )
        self.authenticate()

        response = self.client.post(f"/posts/{post.id}/likes/")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(response.data["liked"])
