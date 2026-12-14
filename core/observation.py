
from datetime import datetime, timezone


class TitanObserver:
    def __init__(self, memory):
        self.memory = memory

    def record(self, source, content):
        observation = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "source": source,
            "content": content
        }

        self.memory.save(observation)
        return observation
