# ======== quiz_game.py ========

from logger import log
from Projectmain import text_input_callback


# =====================================
# INPUT HANDLER (GUI COMPATIBLE)
# =====================================
def get_quiz_input(question):

    log(f"[System]: {question}")
    log("[System]: Waiting for text input...")

    if text_input_callback:
        text = text_input_callback()

        if text:
            log(f"[User]: {text}")
            return text.strip().lower()

    return "None"


# =====================================
# QUIZ GAME
# =====================================
def quiz_game():

    log("[System]: Welcome to the Quick Quiz!")

    questions = [
        {"q": "What is the capital of France?", "a": "paris"},
        {"q": "What is 2 + 2?", "a": "4"},
        {"q": "Who wrote Hamlet?", "a": "shakespeare"}
    ]

    score = 0

    for q in questions:

        ans = get_quiz_input(q["q"])

        if ans == "None":
            continue

        if ans == q["a"]:
            log("[System]: Correct!")
            score += 1
        else:
            log(f"[System]: Wrong! The answer is {q['a']}.")

    log(f"[System]: Quiz finished! Your score: {score}/{len(questions)}")