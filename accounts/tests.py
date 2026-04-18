from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase


class SignupTests(APITestCase):
    def test_signup_creates_user_with_valid_input(self):
        response = self.client.post(
            "/signup/",
            {
                "username": "femiuser",
                "email": "femi@example.com",
                "password": "StrongPass123!",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["user"]["username"], "femiuser")
        self.assertTrue(User.objects.filter(username="femiuser").exists())

    def test_signup_rejects_duplicate_email(self):
        User.objects.create_user(
            username="existinguser",
            email="taken@example.com",
            password="StrongPass123!",
        )

        response = self.client.post(
            "/signup/",
            {
                "username": "newuser",
                "email": "taken@example.com",
                "password": "StrongPass123!",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data["error"], "Validation failed.")
        self.assertIn("email", response.data["details"])

    def test_signup_rejects_weak_password(self):
        response = self.client.post(
            "/signup/",
            {
                "username": "femiuser",
                "email": "femi@example.com",
                "password": "123",
            },
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data["error"], "Validation failed.")
        self.assertIn("password", response.data["details"])
