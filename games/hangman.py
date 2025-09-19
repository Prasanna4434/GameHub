import random
class Hangman:
    def __init__(self):
        self.words = ["python", "programming", "hangman", "developer", "gamehub"]
        self.word = random.choice(self.words)
        self.guessed_letters = []
        self.tries = 6

    def display_word(self):
        return " ".join([letter if letter in self.guessed_letters else "_" for letter in self.word])

    def play(self):
        print("Welcome to Hangman!")
        while self.tries > 0:
            print("\nWord:", self.display_word())
            guess = input("Guess a letter: ").lower()

            if guess in self.guessed_letters:
                print("You already guessed that letter.")
                continue

            self.guessed_letters.append(guess)

            if guess not in self.word:
                self.tries -= 1
                print(f"Wrong guess! Tries left: {self.tries}")

            if all(letter in self.guessed_letters for letter in self.word):
                print("\nYou guessed it! The word was:", self.word)
                return

        print("\nGame Over! The word was:", self.word)
