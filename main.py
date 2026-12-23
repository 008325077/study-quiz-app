# A simple multiple-choice study quiz

import random

QUESTIONS = [
    {
        "Question": "Which Python data type stores a sequence of items?",
        "Choices": ["A. list", "B. integer", "C. boolean", "D. float"],
        "Answer": "A",
    },
    
    {
        "Question": "Which SQL command retrieves rows from a table?",
        "Choices": ["A. UPDATE", "B. SELECT", "C. DELETE", "D. INSERT"],
        "Answer": "B",
    },

    {
        "Question": "What does a loop help a program do?",
        "Choices": [
            "A. Repeat instructions",
            "B. Rename a file",
            "C. Shut down the computer",
            "D. Create a password",
        ],
        "Answer": "A",  
    },

    {
        "Question": "Which symbol starts a comment in Python?",
        "Choices": ["A. //", "B. <!--", "C. #", "D. **"],
        "Answer": "C",
    },
    
    {
        "Question": "Which value represents 'true' or 'false' in Python?",
        "Choices": ["A. string", "B. boolean", "C. list", "D. dictionary"],
        "Answer": "B",
    },

    {
        "Question": "Which Python keyword is used to define a function?",
        "Choices": ["A. make", "B. function", "C. def", "D. return"],
        "Answer": "C",
    },

    {
        "Question": "Which Python operator checks whether two values are equal?",
        "Choices": ["A. =", "B. ==", "C. !=", "D. >="],
        "Answer": "B",
    },

    {
        "Question": "What is the result of len('cat') in Python?",
        "Choices": ["A. 2", "B. 3", "C. 4", "D. 5"],
        "Answer": "B",
    },

    {
        "Question": "Which SQL clause filters rows based on a condition?",
        "Choices": ["A. WHERE", "B. ORDER BY", "C. TABLE", "D. VALUES"],
        "Answer": "A",
    },

    {
        "Question": "Which Python structure stores key-value pairs?",
        "Choices": ["A. tuple", "B. dictionary", "C. set", "D. string"],
        "Answer": "B",
    },

    {
        "Question": "What does the break statement do inside a loop?",
        "Choices": [
            "A. Skips the current loop item",
            "B. Ends the loop",
            "C. Starts a function",
            "D. Repeats the loop forever",
        ],
        "Answer": "B",
    },

    {
        "Question": "Which SQL command adds a new row to a table?",
        "Choices": ["A. INSERT", "B. UPDATE", "C. ALTER", "D. DROP"],
        "Answer": "A",
    },

    {
        "Question": "What is the first index of a Python list?",
        "Choices": ["A. 1", "B. -1", "C. 0", "D. It has no index"],
        "Answer": "C",
    },

    {
        "Question": "Which Python statement runs code only when a condition is true?",
        "Choices": ["A. for", "B. if", "C. import", "D. while"],
        "Answer": "B",
    },
]


def play_quiz():

    score = 0
    missed_questions = []


    print("\nWelcome to the Study Quiz!")
    print("Type A, B, C, or D to answer each question.\n")

    question_order = QUESTIONS.copy()
    random.shuffle(question_order)

    for number, item in enumerate(question_order, start=1):
        print(f"Question {number}: {item['Question']}")
        for choice in item["Choices"]:
            print(choice)

        answer = input("Your answer: ").strip().upper()
        while answer not in {"A", "B", "C", "D"}:
            answer = input("Invalid choice. Please enter A, B, C, or D: ").strip().upper()

        if answer == item["Answer"]:
            print("Correct!\n")
            score += 1

        else:
            print(f"Incorrect. The correct answer is {item['Answer']}.\n")
            missed_questions.append(item)
    percentage = (score / len(QUESTIONS)) * 100
    print(f"You scored {score} out of {len(QUESTIONS)}.")
    print(f"Your percentage score is {percentage:.1f}%.")

    if missed_questions:
        print("\nQuestions to review:")
        for item in missed_questions:
            print(f"- {item['Question']} Correct answer: {item['Answer']}")

    else:
        print(f"\nCongratulations! You answered all questions correctly.")

def main():

    while True:
        play_quiz()
        again = input("Do you want to play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thank you for studying. Goodbye!")
            break


if __name__ == "__main__":
    main()