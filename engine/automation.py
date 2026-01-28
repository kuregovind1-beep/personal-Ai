
'''import datetime
import webbrowser

import eel


@eel.expose
def automate_task(task):
    task = task.lower()

    if "open youtube" in task:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube..."

    elif "search" in task:
        query = task.replace("search", "").strip()
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching Google for {query}"

    elif "date" in task:
        today = datetime.datetime.now().strftime("%B %d, %Y")
        return f"Today's date is {today}"

    elif "time" in task:
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {now}"

    elif "introduce yourself" in task or "who are you" in task:
        return "I am Jarvis, your personal voice assistant. I can help you with basic tasks like searching, opening apps, telling date and time, and more."

    else:
        return "I did not understand that command."'''