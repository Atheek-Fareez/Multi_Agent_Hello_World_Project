# Multi-Agent AI Chat System

A simple Streamlit chat app that uses a multi-agent Groq pipeline.
The project creates English explanations, then generates Tamil and Sinhala teaching-style responses.

## What this project does

- Lets a user type a message in a Streamlit chat interface.
- Uses `agents/explanation_agent.py` to decide whether to answer directly or create an explanation.
- Uses `agents/translator_agent.py` to turn the English explanation into a natural Tamil teaching response.
- Uses `agents/sinhala_translator_agent.py` to turn the English explanation into a natural Sinhala teaching response.
- Uses `agents/final_aggregator_agent.py` to combine all outputs into one final reply.

## Main files

- `streamlit_app.py` — the main web app for users.
- `main.py` — a simple script to run the pipeline manually.
- `requirements.txt` — Python packages the project needs.
- `agents/` — the directory with LLM agent code.
- `.env` — optional file for local environment variables.
- `RAILWAY_DEPLOYMENT_GUIDE.txt` — instructions for hosting on Railway.

## Requirements

- Python 3.11 or newer.
- `pip` installed.
- A valid Groq API key.

## Install dependencies

Open a terminal in the project folder and run:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install --upgrade pip
pip install -r requirements.txt
```

## Configure environment variables

Create a `.env` file in the project root containing:

```text
GROQ_API_KEY=your_groq_api_key_here
```

The app uses this key to call the Groq LLM service.

## Run locally

Start the Streamlit app with:

```bash
.venv\Scripts\activate
streamlit run streamlit_app.py
```

Then open the local URL shown in the terminal.

## How the app works

1. The user types a question or message.
2. `streamlit_app.py` sends the text to the Explanation Agent.
3. The Explanation Agent either returns a direct chat reply or creates an explanation for translation.
4. If translation is needed, the English explanation is sent to both the Tamil and Sinhala agents.
5. The final aggregator combines the English, Tamil, and Sinhala outputs.
6. The combined result is displayed in the Streamlit chat UI.

## Project structure

```text
.
├── README.md
├── RAILWAY_DEPLOYMENT_GUIDE.txt
├── requirements.txt
├── streamlit_app.py
├── main.py
├── .env
├── agents/
│   ├── explanation_agent.py
│   ├── translator_agent.py
│   ├── sinhala_translator_agent.py
│   ├── final_aggregator_agent.py
│   ├── supervisor_agent.py
│   └── agent_utils.py
└── test_groq.py
```

## Deploy to Railway

Follow `RAILWAY_DEPLOYMENT_GUIDE.txt` for step-by-step hosting instructions.

Use this Railway start command:

```bash
streamlit run streamlit_app.py --server.port $PORT --server.address 0.0.0.0 --server.enableCORS false --server.headless true
```

## Notes

- Keep `GROQ_API_KEY` secret.
- If the app fails, check terminal or Railway logs for missing dependencies or environment errors.
- This project is meant as a learning example for multi-agent prompt flow with Groq and Streamlit.
