
from src.ai.gemini_client import generate_response
from src.ai.industry_service import (
    get_available_industries,
    build_industry_prompt
)


def chat_with_aura(
    user_message: str,
    conversation_history: list | None = None,
    industry: str | None = None
) -> str:

    if not user_message or not user_message.strip():
        return "Please enter a message."

    try:

        history = conversation_history or []
        recent_history = history[-10:]

        history_parts = []

        for message in recent_history:

            role = message.get("role", "user").upper()
            content = message.get("content", "")

            if content:
                history_parts.append(
                    f"{role}: {content}"
                )

        history_text = "\n".join(history_parts)

        if industry in get_available_industries():
            industry_context = build_industry_prompt(industry)
        else:
            industry_context = """
You are operating in general business mode.
Provide useful, accurate and professional responses
across different industries.
"""

        prompt = f"""
You are Aura AI, an intelligent multi-industry AI assistant.

INDUSTRY INTELLIGENCE:

{industry_context}

GENERAL RESPONSIBILITIES:

1. Answer clearly and professionally.
2. Understand follow-up questions using conversation history.
3. Explain technical concepts with practical examples.
4. Never invent facts when uncertain.
5. Adapt explanations to the selected industry.
6. Use structured answers when appropriate.
7. Clearly identify assumptions and uncertainty.

CONVERSATION HISTORY:

{history_text if history_text else "No previous conversation."}

LATEST USER MESSAGE:

{user_message}

AURA AI RESPONSE:
"""

        response = generate_response(prompt)

        return response or "No response generated."

    except Exception as error:

        error_message = str(error)

        print(f"Gemini API Error: {error_message}")

        if "503" in error_message or "UNAVAILABLE" in error_message:
            return (
                "Aura AI is temporarily experiencing high demand. "
                "Please wait a moment and try again."
            )

        if "429" in error_message or "RESOURCE_EXHAUSTED" in error_message:
            return (
                "Aura AI has temporarily reached its API usage limit. "
                "Please try again later."
            )

        return (
            "Aura AI encountered an unexpected error. "
            "Please try again."
        )
