"""
GovForm Copilot knowledge layer.

This module provides a controlled interface for retrieving
government-service knowledge from our database.

Important:
- This is NOT an official government database.
- Production information must be verified against current
  official government sources.
"""

from apps.services.models import GovernmentService


def get_service_knowledge(service):
    """
    Convert a GovernmentService database object into a
    clean knowledge object for the RAG layer.
    """

    documents = list(
        service.requirements
        .filter(required=True)
        .order_by("order")
        .values_list("name", flat=True)
    )

    return {
        "service": service.name,
        "state": service.get_state_display(),
        "department": service.department,

        "description": service.description,

        "eligibility": service.eligibility,

        "documents": documents,

        "application_process": service.application_process,

        "fees": service.fees,

        "processing_time": service.processing_time,

        "official_url": service.official_url,

        "source": {
            "name": service.source_name,
            "url": service.source_url,
            "last_verified": str(service.last_verified),
        },
    }


def get_all_active_services():
    """
    Return all active services as knowledge objects.
    """

    services = (
        GovernmentService.objects
        .filter(is_active=True)
        .prefetch_related("requirements")
    )

    return [
        get_service_knowledge(service)
        for service in services
    ]