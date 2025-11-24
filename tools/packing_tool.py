import os
import google.generativeai as genai
from dotenv import load_dotenv


load_dotenv(override=True)

# Set Gemini API key
genai_api_key = os.getenv("GOOGLE_API_KEY")
genai.configure()
if genai_api_key:
    print(f"Gemini API Key exists")
else:
    print("Gemini API Key not set ")


def get_packing_suggestions(city: str, weather: str, kids_info: str = "") -> str:
    """Generate packing suggestions using Gemini LLM"""

    prompt = f"""
You are a friendly travel packing assistant.
Your job is to give short, helpful, conversational packing suggestions.

City: {city}
Weather: {weather}
Kids: {kids_info}

Rules:
- If user has no kids → DO NOT include kid-related items.
- Always sound warm and human.
- Give 6–10 bullet points max.
- Keep the tone helpful and concise.

Return ONLY the final bullet list.
"""

    # # ✅ CORRECT: Use the genai.generate_content method
    # response = genai.GenerativeModel(
    #     model="gemini-1.5-flash",  # Use 'flash' for faster, general-purpose tasks
    #     contents=[prompt],
    #     config={"temperature": 0.7}
    # )
    gemini = genai.GenerativeModel(
        model_name='gemini-2.5-flash-lite',
    )
    response = gemini.generate_content(prompt)
    return response.text
