import random

words = ["ronaldo", "messi", "neymar", "suarez", "benzema", "lewandowski", "vini", "mbappe", "xavi", "modric", "kroos",
         "zidane"]
word = random.choice(words)

hangman = {  #key ko value tuple
    0: (
        "       ",
        "       ",
        "       "),
    1: (
        "   @   ",
        "       ",
        "       "),
    2: (
        "   @   ",
        "   |   ",
        "       "),
    3: (
        "   @   ",
        "  /|   ",
        "       "),
    4: (
        "   @   ",
        "  /|\\ ",
        "       "),
    5: (
        "   @   ",
        "  /|\\ ",
        "  /    "),
    6: (
        "   @   ",
        "  /|\\ ",
        "  / \\ ")
}


def heens(hint):
    hint1 = " ".join(hint)
    print(f"Your hint is: {hint1}")  #list 'hint' converted to string 'hint1'
    print("")


def display(wrong_guess):
    print("Hangman:")
    for line in hangman[wrong_guess]:  # jastai ~ for x in tuple: print(x)
        print(line)


def main():
    wrong_guess = 0
    wcounter = 0  #nachahine
    print("WELCOME TO HANGMAN GAME!")
    print("************************")

    print("")
    print("Random Word Generated")
    print("")

    hint = ["_"] * len(word)
    while True:

        display(wrong_guess)
        heens(hint)

        print("************************")
        guess = input("Enter a letter: ").lower()

        if not len(guess) == 1 or not guess.isalpha():
            print(f"Your guess '{guess}' is not valid.")
            print("")
            continue

        if guess in word:
            for letter in range(len(word)):
                if word[letter] == guess:
                    hint[letter] = guess
        else:
            wcounter += 1  #not req, wrong_guess can work
            wrong_guess += 1
            print("Your Guess was Wrong")
            print("")
        hint2 = hint.copy()
        if " ".join(hint2) == word:  #win condition ko bela terminate garne if block
            print(f"The word was {word.capitalize()}. You are Correct. You've Won")
            break

        if wrong_guess > 5:  #lose condition ko bela terminate garne if block
            display(wrong_guess)
            print(f"The word was {word.capitalize()}. You are Incorrect. You've Lost")
            break

    print("Thanks For Playing!")


if __name__ == "__main__":
    main()
