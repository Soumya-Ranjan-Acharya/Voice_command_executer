# ======== game.py ========
import random
from logger import log

def game_play():
    log("[System]: Welcome to Rock-Paper-Scissors!")

    choices = ["rock", "paper", "scissors"]

    while True:
        user = input("Choose rock, paper, or scissors (or 'quit' to exit): ").strip().lower()

        if user == "quit":
            log("[System]: Thanks for playing!")
            break

        if user not in choices:
            log("[System]: Invalid choice. Try again.")
            continue

        comp = random.choice(choices)
        log(f"[System]: Computer chose: {comp}")

        if user == comp:
            log("[System]: It's a tie!")
        elif (
            (user == "rock" and comp == "scissors")
            or (user == "paper" and comp == "rock")
            or (user == "scissors" and comp == "paper")
        ):
            log("[System]: You win!")
        else:
            log("[System]: You lose!")