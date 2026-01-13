import os
from dotenv import load_dotenv
from groq import Groq

def test_groq_api():
    # Load .env
    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        print("❌ GROQ_API_KEY not found in .env")
        return

    try:
        client = Groq(api_key=api_key)

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a test assistant."},
                {"role": "user", "content": "What is the capital of South Africa? Answer clearly."}
            ],
            max_tokens=20,
        )

        print("✅ Groq API key is working!")
        print("Response:", response.choices[0].message.content)

    except Exception as e:
        print("❌ Groq API test failed")
        print("Error:", str(e))


if __name__ == "__main__":
    test_groq_api()
