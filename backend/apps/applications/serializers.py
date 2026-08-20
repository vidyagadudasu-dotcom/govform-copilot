from rest_framework import serializers
from .models import Application

class ApplicationSerializer(serializers.ModelSerializer):
    service_name = serializers.CharField(source="service.name", read_only=True)
    class Meta:
        model = Application
        fields = [
            "id", "service", "service_name", "application_id", "status",
            "notes", "submitted_at", "created_at", "updated_at"
        ]
