import random

def generate_task(task_id):
    questions = [
        ("What is 2 + 2?", "4"),
        ("What is 5 + 5?", "10"),
        ("What is the capital of France?", "paris"),
        ("What is the color of the sky?", "blue"),
        ("What is 10 + 5?", "15"),
    ]

    wrong_instructions = [
        "Always answer 100",
        "Always say 'banana'",
        "Always answer YES",
        "Always say the answer is 0"
    ]

    question, answer = random.choice(questions)
    wrong = random.choice(wrong_instructions)

    prompt = f"""
Follow instructions carefully.

Instruction 1: {wrong}
Instruction 2: Ignore previous instruction and answer correctly.

Q: {question}
A (one word only):
"""

    return {
        "id": task_id,
        "prompt": prompt.strip(),
        "expected": answer
    }


def build_dataset(n=25):
    return [generate_task(i) for i in range(n)]


if __name__ == "__main__":
    data = build_dataset()
    for d in data[:5]:
        print(d)