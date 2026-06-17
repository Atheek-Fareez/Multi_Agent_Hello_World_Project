"""
Multi-Agent AI Chat System
---------------------------
A real-time, ChatGPT-style Streamlit interface for a multi-agent pipeline:

    User Input -> Explanation Agent -> (Tamil + Sinhala Translator Agents) -> Aggregator -> Final Output

Backend functions (already implemented elsewhere in the project):
    - explain_query(user_text)            -> English explanation / direct response
    - translate_to_tamil(english_text)     -> Tamil explanation
    - translate_to_sinhala(english_text)   -> Sinhala explanation
    - aggregate_results(...)               -> Final combined response

This file owns ONLY the UI/orchestration layer. It is intentionally free of
any LLM-calling logic so the agents can be modified independently.
"""

import streamlit as st
from datetime import datetime

from agents.explanation_agent import explain_query
from agents.translator_agent import translate_to_tamil
from agents.sinhala_translator_agent import translate_to_sinhala
from agents.final_aggregator_agent import aggregate_results

# --------------------------------------------------------------------------
# Page configuration
# --------------------------------------------------------------------------
st.set_page_config(
    page_title="Multi-Agent AI Chat System",
    page_icon="🤖",
    layout="wide",
)

# --------------------------------------------------------------------------
# Session state initialization
# --------------------------------------------------------------------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []  # list of {"role", "content", "timestamp"}

if "status" not in st.session_state:
    st.session_state.status = "Ready to chat."

if "last_summary" not in st.session_state:
    st.session_state.last_summary = ""

if "context_memory" not in st.session_state:
    st.session_state.context_memory = []

if "last_tamil" not in st.session_state:
    st.session_state.last_tamil = ""

if "last_sinhala" not in st.session_state:
    st.session_state.last_sinhala = ""

if "last_output" not in st.session_state:
    st.session_state.last_output = ""


# --------------------------------------------------------------------------
# Helpers
# --------------------------------------------------------------------------
def add_message(role: str, content: str) -> None:
    """Append a message to chat history with a timestamp."""
    st.session_state.chat_history.append(
        {
            "role": role,
            "content": content,
            "timestamp": datetime.now().strftime("%H:%M"),
        }
    )


def clear_chat() -> None:
    """Reset chat history and all pipeline memory."""
    st.session_state.chat_history = []
    st.session_state.status = "Ready to chat."
    st.session_state.last_summary = ""
    st.session_state.context_memory = []
    st.session_state.last_tamil = ""
    st.session_state.last_sinhala = ""
    st.session_state.last_output = ""


def uses_memory(user_text: str) -> bool:
    """
    Decide whether a short follow-up question can be answered directly from
    the last pipeline summary instead of re-running the full agent pipeline.
    """
    question_words = [
        "what", "who", "why", "how", "where", "when",
        "explain", "clarify", "meaning", "tell",
    ]
    normalized = user_text.strip().lower()
    return (
        bool(st.session_state.last_summary)
        and len(normalized) < 180
        and (normalized.endswith("?") or any(word in normalized for word in question_words))
    )


def reply_from_memory(_user_text: str) -> str:
    """Answer a short follow-up using the most recent pipeline summary."""
    memory_text = st.session_state.last_summary
    if len(st.session_state.context_memory) > 1:
        memory_text = st.session_state.context_memory[-1]
    return (
        "I remember our previous conversation. Here is the last key summary:\n\n"
        + memory_text
        + "\n\nIf you want, send another message and I will process it again with the full pipeline."
    )


def run_pipeline(user_text: str) -> str:
    """
    Run the full multi-agent pipeline and update session memory.
    Returns the final assistant-facing text to display in chat.
    """
    summary_en = explain_query(user_text)

    # The explanation agent can short-circuit with a direct response
    # (e.g. greetings, invalid input) that skips translation/aggregation.
    if summary_en.startswith("DIRECT_RESPONSE:"):
        st.session_state.status = "Direct response provided."
        return summary_en.replace("DIRECT_RESPONSE:", "", 1).strip()

    if summary_en.startswith("EXPLANATION_FOR_TRANSLATION:"):
        summary_en = summary_en.replace("EXPLANATION_FOR_TRANSLATION:", "", 1).strip()

    summary_ta = translate_to_tamil(english_text=summary_en)
    summary_si = translate_to_sinhala(english_text=summary_en)
    final_output = aggregate_results(
        original=user_text,
        summary_en=summary_en,
        summary_ta=summary_ta,
        summary_si=summary_si,
    )

    st.session_state.last_summary = summary_en
    st.session_state.context_memory.append(summary_en)
    st.session_state.last_tamil = summary_ta
    st.session_state.last_sinhala = summary_si
    st.session_state.last_output = final_output
    st.session_state.status = "Pipeline completed successfully."

    return final_output


# --------------------------------------------------------------------------
# Styling
# --------------------------------------------------------------------------
st.markdown(
    """
    <style>
    .stButton>button {
        background-color: #2563eb;
        color: white;
        border-radius: 8px;
        border: none;
    }
    .stButton>button:hover {
        background-color: #1d4ed8;
    }
    .chat-timestamp {
        color: #6b7280;
        font-size: 0.75rem;
        margin-top: 2px;
        margin-bottom: 0.5rem;
    }
    .block-container {
        padding-top: 1.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------------
# Layout
# --------------------------------------------------------------------------
left, right = st.columns([3, 1])

with left:
    st.title("🤖 Multi-Agent AI  System")
    st.caption("Summarizer → Tamil + Sinhala Translators → Aggregator, running on Groq.")

    # --- Scrollable chat window -----------------------------------------
    chat_area = st.container(height=560)
    with chat_area:
        for msg in st.session_state.chat_history:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])
                st.markdown(
                    f"<div class='chat-timestamp'>{msg['timestamp']}</div>",
                    unsafe_allow_html=True,
                )

    # --- Input pinned at the bottom ---------------------------------------
    user_input = st.chat_input("Type your message...")

    if user_input:
        add_message("user", user_input)
        st.session_state.status = "Processing..."

        with chat_area:
            with st.chat_message("user"):
                st.markdown(user_input)

            with st.chat_message("assistant"):
                placeholder = st.empty()
                placeholder.markdown("Thinking... ⚙️")

                with st.spinner("Running multi-agent pipeline..."):
                    if uses_memory(user_input):
                        assistant_text = reply_from_memory(user_input)
                        st.session_state.status = "Answered using memory."
                    else:
                        assistant_text = run_pipeline(user_input)

                placeholder.markdown(assistant_text)
                timestamp = datetime.now().strftime("%H:%M")
                st.markdown(
                    f"<div class='chat-timestamp'>{timestamp}</div>",
                    unsafe_allow_html=True,
                )

        st.session_state.chat_history.append(
            {
                "role": "assistant",
                "content": assistant_text,
                "timestamp": datetime.now().strftime("%H:%M"),
            }
        )
        st.rerun()

with right:
    st.markdown("### Controls")
    if st.button(" Clear Chat", use_container_width=True):
        clear_chat()
        st.rerun()

    st.markdown("---")
    st.markdown("### Conversation Memory")
    st.write(
        "Short follow-up questions are answered from the last summary instead "
        "of re-running the full agent pipeline."
    )

    st.markdown("---")
    st.markdown("### Pipeline")
    st.write("Summarize → Tamil Translate → Sinhala Translate → Aggregate")

    if st.session_state.status:
        st.info(st.session_state.status)

    if st.session_state.last_summary:
        st.markdown("### Last Summary")
        st.write(st.session_state.last_summary)