import os
from dotenv import load_dotenv
import gradio as gr

from tools.weather_tool import get_weather
from tools.packing_tool import get_packing_suggestions
from utils.city_extractor import extract_city

# Load environment variables
load_dotenv(override=True)


def travel_agent(user_input: str, history: list):
    """
    Main conversational agent.
    Uses history + current question to detect city, weather, and packing needs.
    """

    # 1️⃣ Build conversation context
    conversation_history = ""
    if history:
        for user_msg, bot_msg in history:
            conversation_history += f"User: {user_msg}\nAgent: {bot_msg}\n"

    # 2️⃣ Detect city
    city = extract_city(user_input)
    if not city:
        return (
            "I couldn't detect the city you're asking about. "
            "Try saying: **'What's the weather in Paris?'**"
        )

    # 3️⃣ Get weather
    weather_resp = get_weather(city)
    if "error" in weather_resp:
        return weather_resp["error"]
    weather_text = weather_resp["weather"]

    # 4️⃣ Detect if user said they have kids (memory from history)
    kids_info = ""
    if "kid" in user_input.lower() or "children" in user_input.lower():
        kids_info = "User is traveling with children"
    elif any("kid" in h[0].lower() for h in history):
        kids_info = "User is traveling with children"
    else:
        kids_info = "No kids"

    # 5️⃣ Get packing list from Gemini
    packing_list = get_packing_suggestions(city, weather_text, kids_info)

    # 6️⃣ Build final conversational response
    final_response = f"""
🗺️ **Here's your travel update for {city.title()}**

**Weather right now:**  
{weather_text}

🎒 **Packing Suggestions (based on your situation):**  
{packing_list}
"""

    return final_response


# -----------------------
# ✅ Gradio Chat Interface
# -----------------------
chatbot = gr.ChatInterface(
    fn=travel_agent,
    title="☁️ WeatherWise Agent - Gemini LLM",
    description="Ask about weather and get personalized packing suggestions using Google Gemini LLM",
)

chatbot.launch()
