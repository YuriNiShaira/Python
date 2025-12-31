import random

words = ("shaira", "yuri", "elgatoti", "skyler", "pikalangot", "goji")

hangman_art = {
    0: ("   ",
        "   ",
        "   "),
    1: ("  o ",
        "   ",
        "   "),
    2: ("  o ",
        "  | ",
        "   "),
    3: ("  o ",
        " /| ",
        "   "),
    4: ("  o ",
        " /|\\",
        "   "),
    5: ("  o ",
        " /|\\",
        " / "),
    6: ("  o ",
        " /|\\",
        " /\\")
}

def display_man(wrong_guesses):
    """Displays the current state of the Hangman."""
    for line in hangman_art[wrong_guesses]:
        print(line)

def display_hint(hint):
    """Displays the current hint."""
    print(" ".join(hint))

def main():
    answer = random.choice(words) 
    hint = ["_"] * len(answer) 
    wrong_guesses = 0  
    guessed_letters = set()  
    is_running = True  

    print("Welcome to Hangman!")

    while is_running:
        display_man(wrong_guesses)  
        display_hint(hint)  

        guess = input("Enter a letter: ").lower()

        
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue

        
        if guess in guessed_letters:
            print(f"You've already guessed '{guess}'. Try again.")
            continue

        guessed_letters.add(guess)  

        if guess in answer:
            
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else:
            print(f"'{guess}' is not in the word.")
            wrong_guesses += 1

       
        if "_" not in hint:
            display_hint(hint)
            print("Congratulations! You've guessed the word!")
            is_running = False
        elif wrong_guesses >= len(hangman_art) - 1:
            display_man(wrong_guesses)
            print(f"Game over! The correct word was: {answer}")
            is_running = False

if __name__ == "__main__":
    main()
