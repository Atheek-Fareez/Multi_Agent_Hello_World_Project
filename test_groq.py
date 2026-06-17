import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()  # loads .env file into environment
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[{"role": "user", "content": "Say hello in one sentence."}]
)
print("✅ Groq connected:", response.choices[0].message.content)