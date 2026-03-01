# ======== gamehub.py ========

import pyttsx3
import speech_recognition as sr
import importlib
from logger import log
from Projectmain import text_input_callback   # IMPORTANT


# =============================
# LOAD GAMES
# =============================
try:
    game_mod = importlib.import_module("game")
    game_play = getattr(game_mod, "game_play")
except Exception:
    def game_play():
        log("[System]: game_play is not available. Please ensure 'game.py' exists.")

try:
    number_game_mod = importlib.import_module("number_game")
    number_game = getattr(number_game_mod, "number_game")
except Exception:
    def number_game():
        log("[System]: number_game is not available. Please ensure 'number_game.py' exists.")

try:
    quiz_game_mod = importlib.import_module("quiz_game")
    quiz_game = getattr(quiz_game_mod, "quiz_game")
except Exception:
    def quiz_game():
        log("[System]: quiz_game is not available. Please ensure 'quiz_game.py' exists.")


# =============================
# SPEAK
# =============================
def speak(text):
    engine = pyttsx3.init("sapi5")
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[1].id)
    engine.setProperty("rate", 150)

    log(f"[Assistant]: {text}")

    engine.say(text)
    engine.runAndWait()
    engine.stop()


# =============================
# LISTEN
# =============================
def listen():

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            log("Listening for your game choice... 🎧")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=6)

        query = recognizer.recognize_google(audio, language="en-in")
        log(f"[User]: {query}")
        return query.lower()

    except sr.WaitTimeoutError:
        log("[System]: Timeout - no game choice detected.")
        return "None"

    except Exception:
        log("[System]: Couldn't understand game choice.")
        return "None"


# =============================
# INPUT HANDLER (VOICE + GUI)
# =============================
def get_input():

    query = listen()

    if query != "None":
        return query

    log("[System]: Waiting for text input...")

    if text_input_callback:
        text = text_input_callback()
        if text:
            log(f"[User]: {text}")
            return text.lower()

    return "None"


# =============================
# GAME HUB
# =============================
def game_hub():

    speak("Welcome to the Game Zone!")
    speak("You can play Rock Paper Scissors, Number Guessing, or Quick Quiz.")
    speak("Which one would you like to play?")

    choice = get_input()

    if choice == "None":
        speak("No game selected.")
        return

    choice = choice.lower()

    # ---- ROCK PAPER SCISSORS ----
    if "rock" in choice or "paper" in choice or "scissors" in choice:
        speak("Starting Rock Paper Scissors! Let's see if you can beat me.")
        game_play()

    # ---- NUMBER GAME ----
    elif "number" in choice or "guess" in choice:
        speak("Alright! Let's start the Number Guessing Game.")
        number_game()

    # ---- QUIZ GAME ----
    elif "quiz" in choice or "question" in choice:
        speak("Let’s test your brainpower with a Quick Quiz!")
        quiz_game()

    else:
        speak("Sorry, I didn’t recognize that game. Please say Rock Paper Scissors, Number Guessing, or Quick Quiz.")