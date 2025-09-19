class GKQuiz:
    def __init__(self):
        # Simple Q&A pairs
        self.questions = [
            {"question": "What is the capital of France?", "answer": "paris"},
            {"question": "Who developed the theory of relativity?", "answer": "einstein"},
            {"question": "What is the largest planet in our solar system?", "answer": "jupiter"},
            {"question": "In which year did India gain independence?", "answer": "1947"},
        ]

    def play(self):
        print("Welcome to GK Quiz!")
        score = 0
        for q in self.questions:
            user_answer = input(q["question"] + " ").lower()
            if user_answer == q["answer"]:
                print("Correct!")
                score += 1
            else:
                print(f"Wrong! Correct answer: {q['answer']}")
        print(f"\nYour score: {score}/{len(self.questions)}")
