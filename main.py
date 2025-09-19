from games.tic_tac_toe import TicTacToe
from games.hangman import Hangman
from games.gk_quiz import GKQuiz
from games.anagram_solver import AnagramSolver

def main():
    while True:
        print("\n=== Welcome to GameHub ===")
        print("1. Tic Tac Toe")
        print("2. Hangman")
        print("3. GK Quiz")
        print("4. Anagram Solver")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            game=TicTacToe()
            game.play()
        elif choice == '2':
            game=Hangman()
            game.play()
        elif choice == '3':
            game=GKQuiz()
            game.play()
        elif choice == '4':
            game=AnagramSolver()
            game.play()
        elif choice == '5':
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
