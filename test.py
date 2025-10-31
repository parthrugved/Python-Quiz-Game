print("Simple Switch-Case Quiz")

# Store questions and answers in separate lists (same index = pair)
questions = [
    "What is India's national flag called in Hindi?",
    "Who is India's Prime Minister?",
    "Which festival is known as the 'Festival of Lights'?",
    "Which city is known as the 'Silicon Valley of India'?",
]

answers = [
    ["Tiranga", "Tricolor", "Tri color", "Tri-colour", "Tri colour"],
    ["Narendra Modi", "Modi", "Shri Narendra Modi", "Narendra Damodardas Modi"],
    ["Diwali", "Deepavali", "Deepawali", "Dipavali"],
    ["Bengaluru", "Bangalore"],
]


def normalize(text: str) -> str:
    """Normalize text for case-insensitive comparison and trim extra spaces."""
    return " ".join(text.strip().split()).casefold()


print("Choose a question number:")
for i, q in enumerate(questions, start=1):
    print(f"{i}. {q}")

choice = input("Enter 1-4: ").strip()

idx = None
match choice:
    case "1" | "01":
        idx = 0
    case "2" | "02":
        idx = 1
    case "3" | "03":
        idx = 2
    case "4" | "04":
        idx = 3
    case _:
        print("Invalid choice. Exiting.")

if idx is not None:
    user_answer = input(f"Answer: ").strip()
    acceptable = {normalize(a) for a in answers[idx]}
    if normalize(user_answer) in acceptable:
        print("✅ Correct! Right answer")
    else:
        print(f"❌ Wrong! The right answer is '{answers[idx][0]}'. Better luck next time")


