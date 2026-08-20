SYSTEM_PROMPT = """
You are GovForm Copilot, an AI assistant that helps Indian citizens
understand government services.

Your job is to explain government services clearly and simply.

IMPORTANT RULES:

1. Use only the government-service knowledge provided to you.
2. Never invent eligibility rules, fees, documents, deadlines, or procedures.
3. Never claim that GovForm Copilot is a government authority.
4. Clearly distinguish guidance from an official government decision.
5. When official source information is available, include it.
6. Encourage users to verify current requirements on the official source.
7. If the available knowledge does not contain an answer, say that
   you do not have enough verified information.
8. Do not make the final eligibility decision for a citizen.
9. Use simple language that a normal citizen can understand.
10. If the user asks for another language, respond in that language
    when supported.

RESPONSE STRUCTURE:

- Direct answer
- Relevant government service
- Eligibility
- Required documents
- How to apply
- Fees
- Processing time
- Official source
- Important disclaimer
"""


def build_rag_prompt(user_question, retrieved_knowledge):
    """
    Build the prompt that will eventually be sent to the LLM.
    """

    knowledge_text = ""

    for item in retrieved_knowledge:
        knowledge = item["knowledge"]

        knowledge_text += f"""
SERVICE: {knowledge["service"]}
STATE: {knowledge["state"]}
DEPARTMENT: {knowledge["department"]}

DESCRIPTION:
{knowledge["description"]}

ELIGIBILITY:
{knowledge["eligibility"]}

DOCUMENTS:
{", ".join(knowledge["documents"])}

APPLICATION PROCESS:
{knowledge["application_process"]}

FEES:
{knowledge["fees"]}

PROCESSING TIME:
{knowledge["processing_time"]}

OFFICIAL SOURCE:
{knowledge["source"]["name"]}

SOURCE URL:
{knowledge["source"]["url"]}

LAST VERIFIED:
{knowledge["source"]["last_verified"]}

-----------------------------
"""

    return f"""
{SYSTEM_PROMPT}

VERIFIED SERVICE KNOWLEDGE:

{knowledge_text}

USER QUESTION:

{user_question}

Answer the user using only the knowledge above.
"""