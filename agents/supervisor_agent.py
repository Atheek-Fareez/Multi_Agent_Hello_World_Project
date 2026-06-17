from bedrock_agentcore import BedrockAgentCoreApp

# Import the tool functions from the other agent files
from agents.explanation_agent import explain_query
from agents.translator_agent import translate_to_tamil
from agents.sinhala_translator_agent import translate_to_sinhala
from agents.final_aggregator_agent import aggregate_results

# BedrockAgentCoreApp instance — main orchestration handler
# Serves as the HTTP endpoint for this multi-agent system
app = BedrockAgentCoreApp()

class SupervisorAgent:
    """
    The Supervisor Agent orchestrates the entire pipeline.
    It knows about all other agents and decides the execution order.
    This is the Orchestration Pattern — a core multi-agent concept.
    """
    
    def __init__(self):
        self.app = app
    
    def run(self, user_text: str) -> str:
        """
        Main pipeline method. Calls each agent function in order.
        Data flows: user_text → summary_en → summary_ta → final_output
        """
        print("\n[Supervisor] 🚀 Pipeline starting...")
        
        # ── STEP 1: Summarize ────────────────────────────────
        print("[Supervisor] 🧠 Calling Explanation Agent (Groq Llama 3)...")
        summary_en = explain_query(user_text)
        print(f"[Supervisor] ✅ Explanation generated: {summary_en[:60]}...")
        
        # ── STEP 2: Translate to Tamil ─────────────────────────
        print("[Supervisor] 🌐 Calling Tamil Translator Agent (Groq Llama 3)...")
        summary_ta = translate_to_tamil(english_text=summary_en)
        print("[Supervisor] ✅ Tamil translation received.")
        
        # ── STEP 3: Translate to Sinhala ────────────────────────
        print("[Supervisor] 🌏 Calling Sinhala Translator Agent (Groq Llama 3)...")
        summary_si = translate_to_sinhala(english_text=summary_en)
        print("[Supervisor] ✅ Sinhala translation received.")
        
        # ── STEP 4: Aggregate ────────────────────────────────
        print("[Supervisor] ✨ Calling Final Aggregator Agent...")
        final_output = aggregate_results(
            original=user_text,
            summary_en=summary_en,
            summary_ta=summary_ta,
            summary_si=summary_si,
        )
        
        print("[Supervisor] 🎉 Pipeline complete!\n")
        return final_output

# Register the main pipeline as the BedrockAgentCoreApp entrypoint
@app.entrypoint
def process_agent_request(user_text: str) -> str:
    """
    HTTP entrypoint for the multi-agent pipeline.
    
    This function is registered with BedrockAgentCoreApp and serves as the
    HTTP POST /invocations endpoint. It orchestrates all agents in sequence.
    
    Args:
        user_text: The user's input text to process
    
    Returns:
        Formatted final output from the pipeline
    """
    supervisor = SupervisorAgent()
    return supervisor.run(user_text)
