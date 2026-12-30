from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Post

class PostTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username="student", password="Testpass123!")
        self.post = Post.objects.create(
            title="Test lesson", body="A sample post", is_published=True, author=self.user
        )

    def test_post_list_200(self):
        response = self.client.get(reverse("posts:list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test lesson")

    def test_create_post_requires_login(self):
        response = self.client.get(reverse("posts:create"))
        self.assertEqual(response.status_code, 302)

    def test_owner_can_delete_post(self):
        self.client.login(username="student", password="Testpass123!")
        response = self.client.post(reverse("posts:delete", args=[self.post.pk]))
        self.assertRedirects(response, reverse("posts:list"))
        self.assertFalse(Post.objects.filter(pk=self.post.pk).exists())
