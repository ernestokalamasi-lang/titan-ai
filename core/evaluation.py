
class TitanEvaluator:

    def evaluate(self, experiment):
        score = 0

        if experiment.get("success"):
            score += 50

        if experiment.get("consistent"):
            score += 30

        if experiment.get("efficient"):
            score += 20

        result = {
            "experiment": experiment,
            "score": score,
            "passed": score >= 70
        }

        return result


if __name__ == "__main__":
    evaluator = TitanEvaluator()

    test = {
        "success": True,
        "consistent": True,
        "efficient": False
    }

    print(evaluator.evaluate(test))
