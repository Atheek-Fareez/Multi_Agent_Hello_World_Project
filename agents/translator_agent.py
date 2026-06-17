import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Groq client (reused)
_client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def translate_to_tamil(english_text: str) -> str:
    """
    High-level Tamil explanation agent.
    Converts English educational text into a teaching-style Tamil explanation.
    """

    if not english_text or len(english_text.strip()) < 30:
        return "INVALID_QUERY: I cannot process this request."

    prompt = f"""
You are a Tamil explanation agent for a multi-agent educational system.

TASK:
Read the English explanation carefully, understand its full meaning, and rewrite it in natural Tamil.
Do not translate word-for-word. Instead, explain the concept clearly in Tamil, with a teaching tone.
Add 1–2 simple real-world examples that help a learner understand the idea.

IMPORTANT RULES:
- Do NOT translate word-by-word.
- Do NOT repeat the English text.
- Do NOT add unrelated information.
- Do NOT hallucinate facts.
- Do NOT process garbage or unusual input.
- If the input is invalid or too short to be a real explanation, return only:
  INVALID_QUERY: I cannot process this request.

OUTPUT FORMAT:
TAMIL_RESPONSE:
<meaning-based Tamil explanation with example(s)>

English Explanation:
{english_text}
"""

    try:
        response = _client.chat.completions.create(
            model="llama-3.1-8b-instant",
            max_tokens=600,
            temperature=0.2,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a high-level Tamil teaching assistant. Your output should be natural, educational, and example-driven."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        translation = response.choices[0].message.content.strip()
        return translation

    except Exception:
        return "INVALID_QUERY: I cannot process this request."
