from rest_framework import serializers
from .models import GovernmentService, ServiceRequirement

class ServiceRequirementSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceRequirement
        fields = ["id", "name", "description", "required", "order"]

class GovernmentServiceSerializer(serializers.ModelSerializer):
    requirements = ServiceRequirementSerializer(many=True, read_only=True)
    state_label = serializers.CharField(source="get_state_display", read_only=True)

    class Meta:
        model = GovernmentService
        fields = [
            "id", "name", "slug", "state", "state_label", "department",
            "description", "eligibility", "application_process", "fees",
            "processing_time", "official_url", "source_name", "source_url",
            "last_verified", "requirements"
        ]
