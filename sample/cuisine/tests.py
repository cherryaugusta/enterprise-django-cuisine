from django.test import TestCase
from django.contrib.auth.models import User
from .models import Cuisine


class CuisineModelTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="testuser",
            password="password123",
        )

    def test_create_cuisine(self):
        cuisine = Cuisine.objects.create(
            name="Test Dish",
            slug="test-dish",
            desc="Test description",
            author=self.user,
            status="published",
        )
        self.assertEqual(str(cuisine), "Test Dish")
