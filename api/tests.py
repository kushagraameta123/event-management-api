from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth.models import User
from .models import Event

class EventTests(APITestCase):
    def setUp(self):
        # Create a user for authentication
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.client.force_authenticate(user=self.user)
        
        # Create an initial event
        self.event_data = {
            'title': 'Test Event',
            'description': 'A description',
            'location': 'Online',
            'start_time': '2024-01-01T10:00:00Z',
            'end_time': '2024-01-01T12:00:00Z',
            'is_public': True
        }
        self.event = Event.objects.create(organizer=self.user, **self.event_data)

    def test_create_event(self):
        """Test creating a new event"""
        url = reverse('event-list')
        response = self.client.post(url, self.event_data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Event.objects.count(), 2)

    def test_rsvp_event(self):
        """Test RSVP functionality"""
        url = reverse('event-rsvp', args=[self.event.id])
        data = {'status': 'Going'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(self.event.rsvps.count(), 1)
        self.assertEqual(self.event.rsvps.first().status, 'Going')