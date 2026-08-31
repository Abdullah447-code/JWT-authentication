from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase


class JwtAuthenticationTests(APITestCase):
	def test_api_home_returns_endpoint_list(self):
		response = self.client.get('/')

		self.assertEqual(response.status_code, status.HTTP_200_OK)
		self.assertEqual(response.json()['message'], 'Simple JWT Auth API')

	def test_register_returns_access_and_refresh_tokens(self):
		response = self.client.post('/register/', {
			'username': 'maya',
			'email': 'maya@example.com',
			'password': 'strong-pass-123',
		}, format='json')

		self.assertEqual(response.status_code, status.HTTP_201_CREATED)
		self.assertIn('access', response.data)
		self.assertIn('refresh', response.data)
		self.assertTrue(User.objects.filter(username='maya').exists())

	def test_profile_requires_jwt_and_returns_current_user(self):
		user = User.objects.create_user(username='maya', password='strong-pass-123')

		unauthenticated = self.client.get('/profile/')
		self.assertEqual(unauthenticated.status_code, status.HTTP_401_UNAUTHORIZED)

		login = self.client.post('/login/', {
			'username': 'maya',
			'password': 'strong-pass-123',
		}, format='json')
		self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {login.data['access']}")
		profile = self.client.get('/profile/')

		self.assertEqual(profile.status_code, status.HTTP_200_OK)
		self.assertEqual(profile.data['username'], user.username)

	def test_short_password_is_rejected(self):
		response = self.client.post('/register/', {
			'username': 'maya',
			'password': 'short',
		}, format='json')

		self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
