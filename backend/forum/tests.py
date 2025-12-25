from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from .models import Category, Thread, Post

User = get_user_model()

class ForumTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.admin = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='adminpass123'
        )
        
        self.category = Category.objects.create(
            name='General Discussion',
            slug='general',
            description='General topics'
        )
        
    def test_create_thread(self):
        """Test creating a new thread"""
        self.client.force_authenticate(user=self.user)
        
        data = {
            'category': self.category.id,
            'title': 'Test Thread',
            'content': {'text': 'This is a test thread content'}
        }
        
        response = self.client.post('/api/forum/threads/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Thread.objects.count(), 1)
        self.assertEqual(Thread.objects.get().title, 'Test Thread')