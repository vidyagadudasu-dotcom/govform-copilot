from apps.services.models import GovernmentService
from ai.knowledge import get_service_knowledge


SERVICE_KEYWORDS = {
    "income certificate": [
        "income",
        "salary",
        "family income",
        "annual income",
        "earnings",
        "proof of income",
        "income proof",
    ],
    "residence certificate": [
        "residence",
        "resident",
        "live",
        "living",
        "address",
        "proof of residence",
        "proof of address",
        "where i live",
    ],
    "caste certificate": [
        "caste",
        "community",
        "caste proof",
        "community certificate",
    ],
    "birth certificate": [
        "birth",
        "born",
        "date of birth",
        "birth record",
    ],
    "death certificate": [
        "death",
        "died",
        "death record",
        "deceased",
    ],
}


def retrieve_services(query, limit=3):
    """
    Retrieve the most relevant government services.

    This is our first semantic-style retrieval layer.
    It uses service-specific intent keywords before
    falling back to database text matching.
    """

    query = query.lower().strip()

    if not query:
        return []

    services = (
        GovernmentService.objects
        .filter(is_active=True)
        .prefetch_related("requirements")
    )

    scored_services = []

    for service in services:

        service_name = service.name.lower()

        searchable_text = " ".join([
            service.name,
            service.description,
            service.eligibility,
            service.application_process,
            service.department,
        ]).lower()

        score = 0

        # -----------------------------------------
        # Strong service-specific intent matching
        # -----------------------------------------

        keywords = SERVICE_KEYWORDS.get(
            service_name,
            []
        )

        for keyword in keywords:

            if keyword in query:
                score += 15

        # -----------------------------------------
        # Exact service-name match
        # -----------------------------------------

        if service_name in query:
            score += 30

        # -----------------------------------------
        # Word matching
        # -----------------------------------------

        words = [
            word.strip(".,!?")
            for word in query.split()
        ]

        for word in words:

            if len(word) < 3:
                continue

            if word in service_name:
                score += 8

            if word in searchable_text:
                score += 2

        # -----------------------------------------
        # Store relevant services
        # -----------------------------------------

        if score > 0:
            scored_services.append(
                (score, service)
            )

    # Highest score first
    scored_services.sort(
        key=lambda item: item[0],
        reverse=True
    )

    return [
        {
            "score": score,
            "knowledge": get_service_knowledge(service),
        }
        for score, service in scored_services[:limit]
    ]