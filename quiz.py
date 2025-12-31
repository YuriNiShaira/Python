questions = ("How old is Shaira",
             "How many cats do I have",
             "Whats my birthyear",
             "How many siblings I have",
             "Whats my fav game")

options = (("A.20", "B.21", "C.22"),
           ("A.10", "B.11", "C.12"),
           ("A.2002", "B.2003", "C.2004"),
           ("A.1", "B.2", "C.3"),
           ("A.ML", "B.ROBLOX", "C.MINECRAFT"))

answers = ("B", "A", "C", "A", "C")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("-" * 20)
    print(question)
    for option in options[question_num]:
        print(option)
    
    guess = input("Enter your answer (A, B, C): ").upper()
    guesses.append(guess)  # <-- You forgot the parentheses here!
    
    if guess == answers[question_num]:
        print("CORRECT")
        score += 1
    else:
        print("WRONG")
    question_num += 1

print("-" * 20)
print("------ RESULT ------")
print("-" * 20)
print(f"Your score is {score} out of {len(questions)}")
print("Correct answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()
print("Your guesses:    ", end="")
for guess in guesses:
    print(guess, end=" ")
print()
