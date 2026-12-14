
class TitanImprovement:

    def __init__(self):
        self.history = []

    def analyze(self, results):
        if not results:
            return "Not enough data to improve."

        average = sum(results) / len(results)

        if average >= 80:
            recommendation = "Maintain current strategy."
        elif average >= 50:
            recommendation = "Test small strategy changes."
        else:
            recommendation = "Review the strategy."

        report = {
            "average_score": average,
            "recommendation": recommendation
        }

        self.history.append(report)
        return report
