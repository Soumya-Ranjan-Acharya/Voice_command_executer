import speech_recognition as sr
import pyttsx3
import datetime
from logger import log

# ==============================
# GUI TEXT INPUT CALLBACK
# ==============================
text_input_callback = None

def set_text_input_callback(cb):
    global text_input_callback
    text_input_callback = cb


recognizer = sr.Recognizer()

# ==============================
# SPEAK FUNCTION
# ==============================
def speak(text, voice_index=1):
    engine = pyttsx3.init("sapi5")
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[voice_index].id)
    engine.setProperty("rate", 130)
    engine.setProperty("volume", 0.8)

    log(f"[Assistant]: {text}")

    engine.say(text)
    engine.runAndWait()
    engine.stop()


# ==============================
# LISTEN FUNCTION
# ==============================
def listen():
    try:
        with sr.Microphone() as source:
            log("Listening... 🎤")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=8)

        query = recognizer.recognize_google(audio, language="en-in")
        log(f"[User]: {query}")
        return query.lower()

    except sr.WaitTimeoutError:
        log("[System]: Timeout - you didn't say anything.")
        return "None"

    except sr.UnknownValueError:
        log("[System]: Sorry, I couldn’t understand.")
        return "None"

    except sr.RequestError:
        log("[System]: Speech recognition service is down.")
        return "None"


# ==============================
# INPUT HANDLER (VOICE + GUI TEXT)
# ==============================
def get_input():

    query = listen()

    if query != "None":
        return query

    # GUI fallback
    log("[System]: Waiting for text input...")

    if text_input_callback:
        text = text_input_callback()
        if text:
            log(f"[User]: {text}")
            return text.lower()

    return "None"


# ==============================
# GREETING
# ==============================
def greetMe():
    hour = int(datetime.datetime.now().hour)
    if hour < 12:
        speak("Good Morning, sir")
    elif hour < 18:
        speak("Good Afternoon, sir")
    else:
        speak("Good Evening, sir")


# ==============================
# MAIN ASSISTANT
# ==============================
def ai_assistant():

    greetMe()
    speak("How can I assist you?")

    while True:

        command = get_input()

        if command == "None":
            continue

        if "hello" in command or "hii" in command or "hi" in command or "hey" in command:
            speak("Hello sir, how can I help you?")

        elif "how are you" in command:
            speak("I'm just a program, but I'm doing great! How about you?")

        elif "time" in command:
            now = datetime.datetime.now().strftime("%H:%M")
            speak(f"The time is {now}")

        elif "exit" in command or "quit" in command:
            speak("Goodbye, see you soon.")
            break

        elif any(word in command for word in ["open", "play", "search", "about"]):

            if "game" in command:
                from gamehub import game_hub
                speak("Sure sir, let's have some fun!")
                game_hub()

            else:
                from DictApp import openappweb
                result = openappweb(command)
                speak(result)

        else:
            speak("Sorry, I didn't understand that.")


if __name__ == "__main__":
    ai_assistant()