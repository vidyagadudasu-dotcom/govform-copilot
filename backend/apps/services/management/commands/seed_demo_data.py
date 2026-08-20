from datetime import date
from django.core.management.base import BaseCommand
from apps.services.models import GovernmentService, ServiceRequirement

SERVICES = [
    {
        "name": "Income Certificate",
        "slug": "income-certificate",
        "state": "AP",
        "department": "Revenue Department",
        "description": "A certificate used to establish the income of an individual or family for eligible official purposes.",
        "eligibility": "Eligibility depends on the applicable state rules and the purpose for which the certificate is requested.",
        "application_process": "Review the official service instructions, prepare the required documents, and submit through the designated official channel.",
        "fees": "Check the current official portal for applicable fees.",
        "processing_time": "Check the current official service information.",
        "official_url": "https://www.ap.gov.in/",
        "source_name": "Government of Andhra Pradesh",
        "source_url": "https://www.ap.gov.in/",
        "requirements": ["Identity proof", "Address/residence proof", "Income-related supporting document", "Recent photograph"],
    },
    {
        "name": "Residence Certificate",
        "slug": "residence-certificate",
        "state": "AP",
        "department": "Revenue Department",
        "description": "A certificate used to establish residence for purposes where proof of residence is required.",
        "eligibility": "Requirements vary by the applicable authority and purpose.",
        "application_process": "Check the official state instructions, prepare the required documents, and submit through the official channel.",
        "fees": "Check the current official portal.",
        "processing_time": "Check the current official service information.",
        "official_url": "https://www.ap.gov.in/",
        "source_name": "Government of Andhra Pradesh",
        "source_url": "https://www.ap.gov.in/",
        "requirements": ["Identity proof", "Address/residence proof", "Supporting residence document"],
    },
    {
        "name": "Caste Certificate",
        "slug": "caste-certificate",
        "state": "AP",
        "department": "Revenue Department",
        "description": "An official certificate used to establish caste/community status where required by applicable rules.",
        "eligibility": "Eligibility and evidence requirements depend on applicable state rules.",
        "application_process": "Review the current official requirements and submit through the designated official channel.",
        "fees": "Check the current official portal.",
        "processing_time": "Check the current official service information.",
        "official_url": "https://www.ap.gov.in/",
        "source_name": "Government of Andhra Pradesh",
        "source_url": "https://www.ap.gov.in/",
        "requirements": ["Identity proof", "Address/residence proof", "Relevant supporting community document"],
    },
    {
        "name": "Birth Certificate",
        "slug": "birth-certificate",
        "state": "AP",
        "department": "Civil Registration",
        "description": "An official record of a person's birth issued through the applicable registration authority.",
        "eligibility": "Registration and certificate rules depend on the place and circumstances of birth.",
        "application_process": "Use the applicable official registration channel and follow the current document requirements.",
        "fees": "Check the current official portal.",
        "processing_time": "Check the current official service information.",
        "official_url": "https://www.ap.gov.in/",
        "source_name": "Government of Andhra Pradesh",
        "source_url": "https://www.ap.gov.in/",
        "requirements": ["Birth-related record or hospital document where applicable", "Parent/guardian identity information"],
    },
    {
        "name": "Death Certificate",
        "slug": "death-certificate",
        "state": "AP",
        "department": "Civil Registration",
        "description": "An official record of a registered death issued through the applicable registration authority.",
        "eligibility": "Registration requirements depend on the circumstances and location of the death.",
        "application_process": "Use the applicable official registration channel and follow the current requirements.",
        "fees": "Check the current official portal.",
        "processing_time": "Check the current official service information.",
        "official_url": "https://www.ap.gov.in/",
        "source_name": "Government of Andhra Pradesh",
        "source_url": "https://www.ap.gov.in/",
        "requirements": ["Death-related record", "Identity information of the applicant/relative where required"],
    },
]

class Command(BaseCommand):
    help = "Seed demo government-service data. Verify all details against current official sources before production use."

    def handle(self, *args, **kwargs):
        for item in SERVICES:
            reqs = item.pop("requirements")
            service, _ = GovernmentService.objects.update_or_create(
                slug=item["slug"],
                defaults={**item, "last_verified": date.today()},
            )
            service.requirements.all().delete()
            for idx, req in enumerate(reqs, start=1):
                ServiceRequirement.objects.create(service=service, name=req, required=True, order=idx)
        self.stdout.write(self.style.SUCCESS(f"Seeded {len(SERVICES)} demo services."))
