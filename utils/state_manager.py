class SessionManager:
    """
    Simple in-memory session manager for conversation state
    """

    def __init__(self):
        self.state = {
            "location": {"state": None, "city": None},
            "weather": None,
            "kids_info": None,
            "asked_for_packing": False,
            "conversation_history": []
        }

    def get_state(self):
        return self.state

    def add_message(self, sender: str, message: str):
        self.state["conversation_history"].append((sender, message))

    def reset(self):
        self.__init__()
