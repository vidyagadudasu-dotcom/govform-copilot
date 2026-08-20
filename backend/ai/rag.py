from ai.retriever import retrieve_services
from ai.prompts import build_rag_prompt


def retrieve_context(user_question, limit=3):
    """
    Retrieve relevant government-service knowledge and
    prepare the context that an LLM can use later.
    """

    retrieved_services = retrieve_services(
        user_question,
        limit=limit,
    )

    prompt = build_rag_prompt(
        user_question,
        retrieved_services,
    )

    return {
        "query": user_question,
        "results": retrieved_services,
        "prompt": prompt,
    }


def get_best_service(user_question):
    """
    Return the highest-ranked service for a user question.
    """

    retrieved = retrieve_services(
        user_question,
        limit=1,
    )

    if not retrieved:
        return None

    return retrieved[0]


def has_relevant_knowledge(user_question):
    """
    Check whether our knowledge base contains
    relevant information for the question.
    """

    results = retrieve_services(
        user_question,
        limit=1,
    )

    return bool(results)