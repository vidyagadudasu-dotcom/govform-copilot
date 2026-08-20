import os

from dotenv import load_dotenv

load_dotenv()


def generate_response(prompt):
    """
    Demo AI response engine.

    This version works without an external LLM API.
    Later we can replace it with a real LLM without
    changing the rest of the RAG architecture.
    """

    prompt_lower = prompt.lower()

    if "income certificate" in prompt_lower:
        return (
            "You may need an Income Certificate.\n\n"
            "It is used to establish the income of an individual "
            "or family for eligible official purposes.\n\n"
            "Documents currently listed in GovForm Copilot:\n"
            "• Identity proof\n"
            "• Address/residence proof\n"
            "• Income-related supporting document\n"
            "• Recent photograph\n\n"
            "Eligibility and application requirements can change. "
            "Please verify the latest information using the official "
            "government source before applying."
        )

    if "residence certificate" in prompt_lower:
        return (
            "You may need a Residence Certificate.\n\n"
            "It can be used to establish residence when proof of "
            "residence is required.\n\n"
            "Documents currently listed in GovForm Copilot:\n"
            "• Identity proof\n"
            "• Address/residence proof\n"
            "• Supporting residence document\n\n"
            "Please verify the latest requirements on the official "
            "government source before applying."
        )

    if "caste certificate" in prompt_lower:
        return (
            "You may need a Caste Certificate.\n\n"
            "Documents currently listed in GovForm Copilot:\n"
            "• Identity proof\n"
            "• Address/residence proof\n"
            "• Relevant supporting community document\n\n"
            "Requirements may vary, so verify the current official "
            "requirements before applying."
        )

    if "birth certificate" in prompt_lower:
        return (
            "You may need a Birth Certificate.\n\n"
            "Documents currently listed in GovForm Copilot:\n"
            "• Birth-related record or hospital document where applicable\n"
            "• Parent/guardian identity information\n\n"
            "Please verify the latest requirements with the official "
            "registration authority."
        )

    if "death certificate" in prompt_lower:
        return (
            "You may need a Death Certificate.\n\n"
            "Documents currently listed in GovForm Copilot:\n"
            "• Death-related record\n"
            "• Identity information of the applicant/relative where required\n\n"
            "Please verify the latest requirements with the official "
            "registration authority."
        )

    return (
        "I can help you understand government services such as "
        "Income Certificates, Residence Certificates, Caste "
        "Certificates, Birth Certificates, and Death Certificates.\n\n"
        "Tell me what you need in simple language, for example:\n"
        "\"I need an income certificate for my scholarship.\""
    )