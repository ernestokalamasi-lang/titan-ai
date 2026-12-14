import json
from pathlib import Path

class TitanMemory:
    def __init__(self, file="memory.json"):
        self.file = Path(file)
        self.data = self.load()

    def load(self):
        if self.file.exists():
            return json.loads(self.file.read_text())
        return []

    def save(self, observation):
        self.data.append({
            "observation": observation
        })
        self.file.write_text(
            json.dumps(self.data, indent=4)
        )

    def recall(self):
        return self.data
