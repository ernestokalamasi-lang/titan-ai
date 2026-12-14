
"""
TITAN AI - Core Engine
First prototype: supervised learning system.
"""

class TitanAI:
    def __init__(self):
        self.name = "TITAN"
        self.version = "0.1.0"
        self.memory = []
        self.experiments = []

    def observe(self, information):
        self.memory.append(information)
        print(f"[TITAN] Observation saved: {information}")

    def evaluate(self, result):
        self.experiments.append(result)
        print(f"[TITAN] Result evaluated: {result}")

    def status(self):
        print("=== TITAN AI ===")
        print(f"Version: {self.version}")
        print(f"Memory entries: {len(self.memory)}")
        print(f"Experiments: {len(self.experiments)}")


if __name__ == "__main__":
    titan = TitanAI()
    titan.observe("TITAN core initialized")
    titan.status()
