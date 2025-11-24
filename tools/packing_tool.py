import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv(override=True)
genai.api_key = os.getenv("GOOGLE_API_KEY")


def get_packing_suggestions(city: str, weather: str, kids_info: str = "No kids") -> str:
    prompt = f"""
You are a travel packing assistant.
City: {city}
Weather: {weather}
Kids info: {kids_info}
Provide a concise bullet list of items to pack in a conversational friendly way.
"""
    gemini = genai.GenerativeModel(
        model_name='gemini-2.5-flash-lite'
    )
    response = gemini.generate_content(prompt)
    return response.text
