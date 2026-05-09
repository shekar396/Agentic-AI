class ConversationState:
    def __init__(self):
        self.pending_action = None
        self.params = {}

    def set_param(self, key, value):
        if value:
            self.params[key] = value

    def get_param(self, key):
        return self.params.get(key)

    def is_complete(self, required_params):
        return all(p in self.params for p in required_params)

    def clear(self):
        self.pending_action = None
        self.params = {}
