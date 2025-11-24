import os
from dotenv import load_dotenv
import gradio as gr
from tools.weather_tool import get_weather
from tools.packing_tool import get_packing_suggestions
from utils.city_extractor import extract_city

# Load environment variables
load_dotenv(override=True)

# Initialize session memory
conversation_state = {
    "state": None,
    "city": None,
    "weather": None,
    "kids_info": None,
    "asked_for_packing": False
}

# --- Main conversational agent ---


def travel_agent(user_input: str, history: list):
    """
    Conversational agent that:
    - Detects state and city
    - Fetches weather
    - Asks about packing
    - Asks about kids info
    - Generates packing list using Gemini
    - Maintains conversational flow
    """

    # 1️⃣ Handle greetings
    greetings = ["hi", "hello", "hey", "good morning",
                 "good afternoon", "good evening"]
    if user_input.lower() in greetings:
        return "Hello! 👋 I'm your travel assistant. Which state or city would you like to check the weather for?"

    # 2️⃣ Ask for state if not yet provided
    if not conversation_state["state"]:
        conversation_state["state"] = user_input
        return f"Great! Which city in {conversation_state['state'].title()} are you asking about?"

    # 3️⃣ Ask for city if not yet provided
    if not conversation_state["city"]:
        city = extract_city(user_input)
        if city:
            conversation_state["city"] = city
        else:
            return "I couldn't detect the city. Please tell me the city name clearly."

    # 4️⃣ Get weather if not yet fetched
    if not conversation_state["weather"]:
        weather_resp = get_weather(conversation_state["city"])
        if "error" in weather_resp:
            return f"Sorry, I couldn't fetch weather for {conversation_state['city']}: {weather_resp['error']}"
        conversation_state["weather"] = weather_resp["weather"]
        return f"🌤️ The current weather in {conversation_state['city'].title()} is:\n{conversation_state['weather']}\nWould you like packing suggestions for this weather? (yes/no)"

    # 5️⃣ Ask for packing if user agrees
    if not conversation_state["asked_for_packing"]:
        if "yes" in user_input.lower():
            conversation_state["asked_for_packing"] = True
            return "Awesome! Are you traveling with kids? If yes, please mention their ages, otherwise type 'no'."
        elif "no" in user_input.lower():
            conversation_state["asked_for_packing"] = True
            return "No worries! You can ask me for packing tips anytime."
        else:
            return "Please answer with 'yes' or 'no' if you want packing suggestions."

    # 6️⃣ Ask for kids info if needed
    if conversation_state["kids_info"] is None:
        if "no" in user_input.lower():
            conversation_state["kids_info"] = "No kids"
        else:
            conversation_state["kids_info"] = user_input
        # Generate packing suggestions
        packing_list = get_packing_suggestions(
            conversation_state["city"],
            conversation_state["weather"],
            conversation_state["kids_info"]
        )
        return f"🎒 **Packing Suggestions for {conversation_state['city'].title()}:**\n{packing_list}\n\nI can also provide travel tips, food recommendations, or kid-friendly activities! Just ask. 🙂"

    # 7️⃣ If all info collected, respond conversationally
    return "Thank you. Have a nice travel🙂"


# --- Gradio Chat Interface ---
chatbot = gr.ChatInterface(
    fn=travel_agent,
    title="☁️ WeatherWise Agent - Gemini LLM",
    description=(
        "Hello! I’m your friendly travel assistant. Ask me about weather, packing tips, "
        "and I can even suggest kid-friendly or adult-only travel advice. 🌍🧳"
    ),
)
chatbot.launch()
