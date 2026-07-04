import os
from dotenv import load_dotenv
from openai import OpenAI

# ---------- Ye line CHANGE karo ----------
load_dotenv(override=True)  # <-- Yeh .env ko OS variable pe override karega

api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_BASE_URL")

print(f"🔑 Loaded API Key: {api_key[:8] if api_key else 'NOT FOUND'}...")
print(f"📡 Loaded Base URL: {base_url if base_url else 'NOT FOUND'}")

if not api_key:
    print("❌ ERROR: OPENAI_API_KEY not found in .env file!")
    exit()
if not base_url:
    print("❌ ERROR: OPENAI_BASE_URL not found in .env file!")
    exit()

try:
    client = OpenAI(
        api_key=api_key,
        base_url=base_url
    )
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": "Hello"}],
        max_tokens=10
    )
    print("✅ Success:", response.choices[0].message.content)
except Exception as e:
    print("❌ API Failed:", e)