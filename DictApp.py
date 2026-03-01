# DictApp.py
import os
import webbrowser
import urllib.parse

# ======== Desktop Apps ========
apps = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "word": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
    "excel": r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
    "powerpoint": r"C:\Program Files\Microsoft Office\root\Office16\POWERPNT.EXE",
}

# ======== Common Websites ========
websites = {
    "youtube": "https://www.youtube.com",
    "google": "https://www.google.com",
    "wikipedia": "https://www.wikipedia.org",
    "github": "https://github.com",
    "chatgpt": "https://chat.openai.com",
    "perplexity": "https://www.perplexity.ai",
    "canva": "https://www.canva.com",
    "claude ai": "https://claude.ai",
    "twitter": "https://twitter.com",
}


# ======== Function to Open App / Website / Search
def openappweb(command: str) -> str:
    command = command.lower()

    # ---- YouTube  search ----
    if "youtube" in command:
        query = ""
        if "play" in command:
            query = command.split("play", 1)[1].replace("on youtube", "").strip()
        elif "search" in command:
            query = command.split("search", 1)[1].replace("on youtube", "").strip()

        if query:
            search_url = f"https://www.youtube.com/results?search_query={urllib.parse.quote(query)}"
            webbrowser.open(search_url)
            return f"Playing {query} on YouTube"
        else:
            webbrowser.open("https://www.youtube.com")
            return "Opening YouTube"

    # Google search 
    if "google" in command:
        query = ""
        if "search" in command:
            query = command.split("search", 1)[1].replace("on google", "").strip()
        elif "about" in command:
            query = command.split("about", 1)[1].replace("on google", "").strip()

        if query:
            search_url = f"https://www.google.com/search?q={urllib.parse.quote(query)}"
            webbrowser.open(search_url)
            return f"Searching {query} on Google"
        else:
            webbrowser.open("https://www.google.com")
            return "Opening Google"

    # ---- Wikipedia topic ----
    if "wikipedia" in command:
        query = ""
        if "search" in command:
            query = command.split("search", 1)[1].replace("on wikipedia", "").strip()
        elif "about" in command:
            query = command.split("about", 1)[1].replace("on wikipedia", "").strip()

        if query:
            search_url = f"https://en.wikipedia.org/wiki/{urllib.parse.quote(query)}"
            webbrowser.open(search_url)
            return f"Showing Wikipedia page for {query}"
        else:
            webbrowser.open("https://www.wikipedia.org")
            return "Opening Wikipedia"

    #  Open desktop apps
    for app in apps:
        if app in command:
            try:
                os.startfile(apps[app])
                return f"Opening {app}"
            except Exception as e:
                return f"Couldn't open {app}. Error: {e}"

    #  Open normal websites 
    for site in websites:
        if site in command:
            try:
                webbrowser.open(websites[site])
                return f"Opening {site}"
            except Exception as e:
                return f"Couldn't open {site}. Error: {e}"

    return "Sorry, I couldn't find that app or website."


# ======== Function to Close Apps ========
def closeappweb(command: str) -> str:
    command = command.lower()
    for app in apps:
        if app in command:
            try:
                os.system(f"taskkill /f /im {apps[app].split(os.sep)[-1]}")
                return f"Closed {app}"
            except Exception as e:
                return f"Failed to close {app}. Error: {e}"
    return "Couldn't find that app to close."
