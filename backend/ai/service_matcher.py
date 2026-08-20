from apps.services.models import GovernmentService


KEYWORDS = {
    # Income Certificate
    "income": "income-certificate",
    "salary": "income-certificate",
    "family income": "income-certificate",
    "earnings": "income-certificate",
    "financial": "income-certificate",
    "scholarship": "income-certificate",

    # Residence Certificate
    "residence": "residence-certificate",
    "resident": "residence-certificate",
    "address": "residence-certificate",
    "live in": "residence-certificate",
    "living in": "residence-certificate",
    "proof of residence": "residence-certificate",
    "proof that i live": "residence-certificate",
    "where i live": "residence-certificate",
    "residential": "residence-certificate",

    # Caste Certificate
    "caste": "caste-certificate",
    "community": "caste-certificate",
    "social category": "caste-certificate",

    # Birth Certificate
    "birth": "birth-certificate",
    "born": "birth-certificate",
    "newborn": "birth-certificate",
    "register a birth": "birth-certificate",

    # Death Certificate
    "death": "death-certificate",
    "deceased": "death-certificate",
    "died": "death-certificate",
    "register a death": "death-certificate",
}


def match_service(message):
    text = message.lower().strip()

    # Check longer phrases first
    # so that phrases like "proof of residence"
    # are matched before individual words.
    for keyword in sorted(KEYWORDS, key=len, reverse=True):
        if keyword in text:
            slug = KEYWORDS[keyword]

            return GovernmentService.objects.filter(
                slug=slug,
                is_active=True
            ).first()

    return None