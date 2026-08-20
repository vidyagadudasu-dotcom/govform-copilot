from django.test import TestCase
from .models import GovernmentService

class ServiceModelTest(TestCase):
    def test_service_string(self):
        service = GovernmentService.objects.create(
            name="Test Service",
            slug="test-service",
            description="Test",
            eligibility="Test",
            application_process="Test",
            source_name="Test Source",
            source_url="https://example.com",
            last_verified="2026-08-18",
        )
        self.assertEqual(str(service), "Test Service")
