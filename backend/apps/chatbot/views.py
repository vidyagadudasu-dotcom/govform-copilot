import uuid

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import ChatSession, ChatMessage
from .serializers import ChatMessageSerializer

from ai.service_matcher import match_service
from ai.llm import generate_response


@api_view(["POST"])
def chat(request):
    message = str(request.data.get("message", "")).strip()
    session_key = str(request.data.get("session_key", "")).strip()

    # -----------------------------------------
    # Validate message
    # -----------------------------------------
    if not message:
        return Response(
            {
                "success": False,
                "error": "Please enter a message."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    # -----------------------------------------
    # Create or reuse chat session
    # -----------------------------------------
    if not session_key:
        session_key = str(uuid.uuid4())

    session, _ = ChatSession.objects.get_or_create(
        session_key=session_key
    )

    # -----------------------------------------
    # Save user message
    # -----------------------------------------
    ChatMessage.objects.create(
        session=session,
        role="user",
        content=message
    )

    # -----------------------------------------
    # Find relevant government service
    # -----------------------------------------
    service = match_service(message)

    # -----------------------------------------
    # Prepare service information
    # -----------------------------------------
    document_names = []

    if service:
        requirements = list(
            service.requirements
            .order_by("order")
            .values("name", "required")
        )

        document_names = [
            requirement["name"]
            for requirement in requirements
            if requirement["required"]
        ]

    # -----------------------------------------
    # Generate AI answer
    # -----------------------------------------
    if service:

        try:
            answer = generate_response(message)

        except Exception:
            # -----------------------------------------
            # Fallback answer if AI fails
            # -----------------------------------------
            answer = (
                f"I think you may need a **{service.name}**.\n\n"
                f"### What is it?\n"
                f"{service.description}\n\n"
                f"### Eligibility\n"
                f"{service.eligibility}\n\n"
                f"### Documents\n"
                + "\n".join(
                    f"- {document}"
                    for document in document_names
                )
                + "\n\n"
                f"### How to apply\n"
                f"{service.application_process}\n\n"
                f"### Fees\n"
                f"{service.fees}\n\n"
                f"### Processing time\n"
                f"{service.processing_time}\n\n"
                f"### Important\n"
                f"This is guidance from GovForm Copilot, not an official "
                f"government decision. Requirements can change, so verify "
                f"the latest information on the official source before applying."
            )

    else:

        answer = (
            "I can help you find the right government service. 🤝\n\n"
            "Try describing your situation in simple language.\n\n"
            "For example:\n"
            "- I need an income certificate for a scholarship.\n"
            "- I need proof of residence.\n"
            "- My college asked for a caste certificate.\n"
            "- I need to register a birth.\n\n"
            "You don't need to know the exact government terminology."
        )

    # -----------------------------------------
    # Save assistant response
    # -----------------------------------------
    assistant_message = ChatMessage.objects.create(
        session=session,
        role="assistant",
        content=answer,
        service=service
    )

    # -----------------------------------------
    # Structured service information
    # -----------------------------------------
    service_data = None

    if service:
        service_data = {
            "id": service.id,
            "name": service.name,
            "slug": service.slug,
            "state": service.get_state_display(),
            "department": service.department,

            "eligibility": service.eligibility,

            "documents": document_names,

            "application_process": service.application_process,

            "fees": service.fees,

            "processing_time": service.processing_time,

            "official_url": service.official_url,

            "source": {
                "name": service.source_name,
                "url": service.source_url,
                "last_verified": service.last_verified,
            },

            "disclaimer": (
                "GovForm Copilot provides informational guidance. "
                "The official government authority makes the final decision."
            ),
        }

    # -----------------------------------------
    # Final API response
    # -----------------------------------------
    return Response(
        {
            "success": True,

            "session_key": session.session_key,

            "message": ChatMessageSerializer(
                assistant_message
            ).data,

            "service": service_data,
        }
    )