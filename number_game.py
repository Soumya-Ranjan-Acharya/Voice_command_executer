# ======== number_game.py ========

import random
from logger import log
from Projectmain import text_input_callback


def get_number_input():

    log("[System]: Waiting for number input...")

    if text_input_callback:
        text = text_input_callback()

        if text:
            log(f"[User]: {text}")
            return text.strip()

    return "None"


def number_game():

    log("[System]: Welcome to the Number Guessing Game!")

    number = random.randint(1, 100)
    attempts = 0

    while True:

        guess = get_number_input()

        if guess == "None":
            continue

        if guess.lower() == "quit":
            log(f"[System]: The number was {number}. Thanks for playing!")
            break

        if not guess.isdigit():
            log("[System]: Please enter a valid number.")
            continue

        guess = int(guess)
        attempts += 1

        if guess < number:
            log("[System]: Too low!")

        elif guess > number:
            log("[System]: Too high!")

        else:
            log(f"[System]: Congratulations! You guessed in {attempts} attempts.")
            break