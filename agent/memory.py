class AgentMemory:
    def __init__(self):
        self.logs = []

    def add(self, entry):
        self.logs.append(entry)

    def get_logs(self):
        return self.logs