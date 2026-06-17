# Multi-Agent System with BedrockAgentCore

## Project Structure

This is a fully functional multi-agent system built with **AWS BedrockAgentCore** and **Groq LLM API**.

### Architecture

```
main.py (CLI entry point)
  ↓
SupervisorAgent (orchestration)
  ├→ summarizer_agent.py (Groq Llama 3)
  ├→ translator_agent.py (Groq Llama 3 → Tamil)
  └→ final_aggregator_agent.py (result formatting)
```

### BedrockAgentCore Integration

**Key Components:**

1. **BedrockAgentCoreApp** (`agents/supervisor_agent.py`)
   - Serves as the HTTP endpoint handler for AWS Bedrock deployment
   - Uses `@app.entrypoint` decorator to expose the main pipeline as HTTP POST `/invocations`

2. **SupervisorAgent** 
   - Implements the orchestration pattern
   - Calls agents in sequence: Summarize → Translate → Aggregate

3. **Agent Functions** (plain Python functions)
   - `summarize_text()`: Condenses input to 2-3 sentences
   - `translate_to_tamil()`: Translates English summary to Tamil
   - `aggregate_results()`: Formats final output

### Deployment

The project is ready for AWS Bedrock deployment. The `@app.entrypoint` decorator registers `process_agent_request()` as the main handler, making it callable via HTTP.

### Running Locally

```bash
python main.py
```

### API Configuration

- **LLM Provider:** Groq
- **Model:** `llama-3.1-8b-instant`
- **API Key:** Set via `.env` file (`GROQ_API_KEY`)

### Fixed Issues

1. ✅ Replaced deprecated Groq model `llama3-8b-8192` with `llama-3.1-8b-instant`
2. ✅ Removed unsupported `bedrock_agentcore.tools.tool` decorator
3. ✅ Updated to use proper `BedrockAgentCoreApp` API with `@app.entrypoint`
4. ✅ Removed unsupported `register_tool()` calls
5. ✅ Proper HTTP endpoint registration for Bedrock deployment

### File Changes Summary

| File | Change |
|------|--------|
| `agents/supervisor_agent.py` | Added `@app.entrypoint` decorator; removed `register_tool` calls |
| `agents/summarizer_agent.py` | Removed `@tool` decorator; updated model to `llama-3.1-8b-instant` |
| `agents/translator_agent.py` | Removed `@tool` decorator; updated model to `llama-3.1-8b-instant` |
| `agents/final_aggregator_agent.py` | Removed `@tool` decorator |
| `test_groq.py` | Updated model to `llama-3.1-8b-instant` |
