def aggregate_results(
    original: str,
    summary_en: str,
    summary_ta: str,
    summary_si: str,
) -> str:
    """
    Combines all agent outputs into a formatted final response.
    Does NOT call any LLM — pure Python string formatting only.
    
    Args:
        original:   The user's original input text
        summary_en: English summary from Summarizer Agent
        summary_ta: Tamil translation from Translator Agent
        summary_si: Sinhala translation from Sinhala Translator Agent
    Returns:
        A clean, formatted string for display to the user
    """
    
    line = "═" * 52  # decorative separator line
    
    # Python f-strings let you embed variables directly in text
    # [:120] slices the string to first 120 characters
    output = f"""

  ✅  MULTI-AGENT PIPELINE — COMPLETE
  🤖  Powered by AWS AgentCore + Groq (Llama 3)
{line}

📄  ORIGINAL TEXT (preview):
{original[:120].strip()}...

📝  ENGLISH SUMMARY:
{summary_en}

🌐  TAMIL TRANSLATION (தமிழ்):
{summary_ta}

🌏  SINHALA TRANSLATION (සිංහල):
{summary_si}

{line}"""
    
    return output