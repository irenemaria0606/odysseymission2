
import json
import os

# Quiz Game - General Knowledge
# Questions and best score are saved in state.json

FILE_NAME = "state.json"

# Five default questions
DEFAULT_QUIZZES = [
    {
        "question": "What is the capital city of Japan?",
        "choices": ["Seoul", "Tokyo", "Beijing", "Bangkok"],
        "answer": 2
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "choices": ["Venus", "Jupiter", "Mars", "Saturn"],
        "answer": 3
    },
    {
        "question": "How many continents are there?",
        "choices": ["Five", "Six", "Seven", "Eight"],
        "answer": 3
    },
    {
        "question": "What is the largest ocean in the world?",
        "choices": [
            "Atlantic Ocean",
            "Indian Ocean",
            "Arctic Ocean",
            "Pacific Ocean"
        ],
        "answer": 4
    },
    {
        "question": "Which language is primarily used for web page structure?",
        "choices": ["Python", "HTML", "Java", "SQL"],
        "answer": 2
    }
]


# Load saved data or create a new state file
def load_data():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, dict):
                raise ValueError("Invalid data format")

            if not isinstance(data.get("quizzes"), list):
                raise ValueError("Invalid quiz list")

            return data

        except (json.JSONDecodeError, ValueError):
            print("Invalid state file. Creating a new one.")

    return {
        "quizzes": DEFAULT_QUIZZES.copy(),
        "best_score": 0,
        "best_score_details": "No games played yet"
    }


# Save data to JSON using UTF-8
def save_data():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


# Display all available quizzes
def quiz_list():
    print("\n========== QUIZ LIST ==========")

    if not data["quizzes"]:
        print("No quizzes available.")
        return

    for index, quiz in enumerate(data["quizzes"], start=1):
        print(f"\n{index}. {quiz['question']}")
        for number, choice in enumerate(quiz["choices"], start=1):
            print(f"   {number}. {choice}")


# Add a new quiz
def add_quiz():
    print("\n========== ADD QUIZ ==========")

    question = input("Enter your question: ").strip()

    if not question:
        print("Question cannot be empty.")
        return

    choices = []

    for i in range(4):
        choice = input(f"Enter choice {i + 1}: ").strip()

        if not choice:
            print("Choices cannot be empty.")
            return

        choices.append(choice)

    if len(set(choice.casefold() for choice in choices)) != 4:
        print("All four choices must be different.")
        return

    while True:
        try:
            answer = int(input("Enter the correct answer (1-4): "))

            if 1 <= answer <= 4:
                break

            print("Please enter a number between 1 and 4.")

        except ValueError:
            print("Please enter a valid number.")

    new_quiz = {
        "question": question,
        "choices": choices,
        "answer": answer
    }

    data["quizzes"].append(new_quiz)
    save_data()

    print("\nQuiz added successfully!")


# Play the quiz game
def play_quiz():
    print("\n========== PLAY QUIZ ==========")

    quizzes = data["quizzes"]

    if not quizzes:
        print("No quizzes available. Please add a quiz first.")
        return

    score = 0
    total = len(quizzes)

    for index, quiz in enumerate(quizzes, start=1):
        print(f"\nQuestion {index}/{total}")
        print(quiz["question"])

        for number, choice in enumerate(quiz["choices"], start=1):
            print(f"{number}. {choice}")

        while True:
            try:
                answer = int(input("Your answer (1-4): "))

                if 1 <= answer <= 4:
                    break

                print("Please choose between 1 and 4.")

            except ValueError:
                print("Please enter a valid number.")

        if answer == quiz["answer"]:
            print("Correct!")
            score += 1
        else:
            correct = quiz["choices"][quiz["answer"] - 1]
            print(f"Wrong! The correct answer is {correct}.")

    # Calculate score percentage
    percentage = (score / total) * 100

    print("\n========== QUIZ RESULT ==========")
    print(f"Your score: {score}/{total}")
    print(f"Percentage: {percentage:.2f}%")

    # Update best score if the new result is higher
    if percentage > data["best_score"]:
        data["best_score"] = percentage
        data["best_score_details"] = f"{score}/{total}"
        save_data()
        print("Congratulations! New best score!")

    print("=================================")


# Display the highest score
def check_score():
    print("\n========== BEST SCORE ==========")
    print(f"Best Score: {data['best_score']:.2f}%")
    print(f"Score Details: {data['best_score_details']}")
    print("================================")


# Main menu
def main():
    while True:
        print("\n========== QUIZ MASTER ==========")
        print("1. Play Quiz")
        print("2. Add Quiz")
        print("3. Quiz List")
        print("4. Check Score")
        print("5. Exit")

        choice = input("Select menu (1-5): ").strip()

        if choice == "1":
            play_quiz()

        elif choice == "2":
            add_quiz()

        elif choice == "3":
            quiz_list()

        elif choice == "4":
            check_score()

        elif choice == "5":
            print("Thank you for playing. Goodbye!")
            break

        else:
            print("Invalid selection. Please choose 1-5.")


# Load existing data before starting the game
data = load_data()

# Create state.json with default questions on first run
save_data()

# Start the application
if __name__ == "__main__":
    main()
