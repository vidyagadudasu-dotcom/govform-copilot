from django.db.models import Q
from rest_framework import generics

from .models import GovernmentService
from .serializers import GovernmentServiceSerializer


class ServiceListView(generics.ListAPIView):
    serializer_class = GovernmentServiceSerializer

    def get_queryset(self):
        services = (
            GovernmentService.objects
            .filter(is_active=True)
            .prefetch_related("requirements")
        )

        query = self.request.query_params.get("q", "").strip()
        state = self.request.query_params.get("state", "").strip()

        if query:
            # -----------------------------------------
            # Strong keyword matching
            # -----------------------------------------
            keyword_map = {
                "income": "income-certificate",
                "salary": "income-certificate",
                "earnings": "income-certificate",
                "scholarship": "income-certificate",
                "family income": "income-certificate",

                "residence": "residence-certificate",
                "resident": "residence-certificate",
                "address": "residence-certificate",
                "live in": "residence-certificate",
                "living in": "residence-certificate",
                "proof of residence": "residence-certificate",
                "proof that i live": "residence-certificate",
                "where i live": "residence-certificate",

                "caste": "caste-certificate",
                "community": "caste-certificate",

                "birth": "birth-certificate",
                "born": "birth-certificate",
                "register a birth": "birth-certificate",

                "death": "death-certificate",
                "died": "death-certificate",
                "deceased": "death-certificate",
                "register a death": "death-certificate",
            }

            query_lower = query.lower()

            # -----------------------------------------
            # Find the strongest matching service
            # -----------------------------------------
            matched_slug = None

            for keyword in sorted(
                keyword_map.keys(),
                key=len,
                reverse=True
            ):
                if keyword in query_lower:
                    matched_slug = keyword_map[keyword]
                    break

            # -----------------------------------------
            # If a strong match exists, return it first
            # -----------------------------------------
            if matched_slug:
                matched_service = services.filter(
                    slug=matched_slug
                ).first()

                if matched_service:
                    return services.filter(
                        id=matched_service.id
                    )

            # -----------------------------------------
            # Fallback: normal database search
            # -----------------------------------------
            ignored_words = {
                "i", "need", "want", "a", "an", "the",
                "for", "my", "some", "please", "help",
                "with", "to", "get", "apply",
                "application", "certificate", "in",
                "and", "of", "that", "is", "me"
            }

            words = [
                word.lower()
                for word in query_lower
                .replace(",", " ")
                .split()
                if word.lower() not in ignored_words
            ]

            search_query = Q()

            search_query |= Q(name__icontains=query)
            search_query |= Q(description__icontains=query)
            search_query |= Q(eligibility__icontains=query)
            search_query |= Q(department__icontains=query)

            for word in words:
                search_query |= Q(name__icontains=word)
                search_query |= Q(description__icontains=word)
                search_query |= Q(eligibility__icontains=word)

            services = services.filter(
                search_query
            ).distinct()

        if state:
            services = services.filter(state=state)

        return services


class ServiceDetailView(generics.RetrieveAPIView):
    serializer_class = GovernmentServiceSerializer

    queryset = (
        GovernmentService.objects
        .filter(is_active=True)
        .prefetch_related("requirements")
    )

    lookup_field = "slug"