from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model
from planetarium.models import PlanetariumDome, ShowTheme, AstronomyShow, ShowSession


class PlanetariumApiTests(APITestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(email="test@example.com", password="testpass123")
        self.client.force_authenticate(user=self.user)
        self.dome = PlanetariumDome.objects.create(name="Main Dome", rows=10, seats_in_row=20)
        self.theme = ShowTheme.objects.create(name="Stars")
        self.show = AstronomyShow.objects.create(title="Night Sky", description="Beautiful stars")
        self.show.themes.add(self.theme)
        from datetime import datetime, timedelta
        self.session = ShowSession.objects.create(
            show_time=datetime.now(),
            astronomy_show=self.show,
            planetarium_dome=self.dome
        )

    def test_list_sessions(self):
        url = reverse("planetarium:sessions-list")
        resp = self.client.get(url)
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        self.assertTrue(len(resp.data) >= 1)

    def test_create_reservation_and_ticket(self):
        url = reverse("planetarium:reservations-list")
        payload = {
            "tickets": [
                {"row": 1, "seat": 1, "show_session": self.session.id},
                {"row": 1, "seat": 2, "show_session": self.session.id},
            ]
        }
        resp = self.client.post(url, payload, format="json")
        self.assertEqual(resp.status_code, status.HTTP_201_CREATED)
        self.assertEqual(len(resp.data["tickets"]), 2)
