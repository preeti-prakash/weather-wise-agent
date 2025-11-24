from tools.packing_tool import get_packing_suggestions


class PackingAgent:
    def get_packing(self, state):
        city = state["location"]["city"]
        weather = state["weather"]
        kids_info = state["kids_info"] or "No kids"
        return get_packing_suggestions(city, weather, kids_info)
