import os
from groq import Groq
from dotenv import load_dotenv

# load_dotenv() reads your .env file and loads GROQ_API_KEY
# into the environment so os.getenv() can find it
load_dotenv()

# Create one Groq client — reused for every call in this agent
_client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def explain_query(user_query: str) -> str:
    """
    Provides a clear, beginner-friendly explanation for the user's query.

    This agent acts as the first intelligence layer. It either returns a
    direct conversational response for casual chat, or a structured explanation
    formatted for translation.
    """

    prompt = f"""
You are an Explanation Agent in a multi-agent AI system.

Your job is to understand the user query deeply and produce one of two outputs.

RULES:
- If the input is a greeting, casual chat, or simple assistant request, return a direct friendly response.
- If the input is technical, educational, informational, or conceptual, provide a clear explanation.
- Do NOT summarize.
- Do NOT translate.
- Do NOT shorten meaning unnecessarily.
- Do NOT add multiple languages.
- Do NOT include markdown formatting.
- Do NOT include labels inside the explanation text.
- Use simple, structured English and preserve correctness.

OUTPUT FORMAT:
- DIRECT_RESPONSE: <reply>
- EXPLANATION_FOR_TRANSLATION: <explanation>

User Query:
{user_query}
"""

    # chat.completions.create is the main Groq API call
    # It works exactly like the OpenAI API (same interface)
    response = _client.chat.completions.create(
        model="llama-3.1-8b-instant",
        max_tokens=200,            # Limit response length
        temperature=0.3,           # Low temp = more focused, less random
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    
    # Extract the text from the response object
    # .choices[0].message.content is the standard path
    summary = response.choices[0].message.content.strip()
    return summary