class Reflection:

    def review(self, question, answer):

        score = 100
        issues = []

        if not answer or len(answer.strip()) == 0:
            score -= 100
            issues.append("Empty answer")

        if len(answer) < 40:
            score -= 25
            issues.append("Answer is very short")

        if "I don't know" in answer:
            score -= 20
            issues.append("Low confidence")

        if "cannot" in answer.lower():
            score -= 10
            issues.append("Possible limitation")

        return {
            "score": score,
            "issues": issues,
            "good": score >= 80
        }