
#import eel
#from playsound import playsound 

#@eel.expose

#def playAssistantSound():
   # music_dir="engine\\www\\assets\\audio\\www_assets_audio_start_sound.mp3"
    #playsound(music_dir)

import os
from playsound import playsound 
import eel
import pygame

from engine.command import speak
from engine.config import ASSISTANT_NAME

pygame.mixer.init()



@eel.expose

def play_assistant_sound():
    sound_file ="engine\\www\\assets\\audio\\www_assets_audio_start_sound.mp3"
    pygame.mixer.music.load(sound_file)
    pygame.mixer.music.play()

def openCommand(query):
    query = query.lower().replace("assistant", "").replace("open", "").strip()

    app_paths = {
        "notepad": r"C:\Windows\System32\notepad.exe",
        "calculator": r"C:\Windows\System32\calc.exe",
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "edge": r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        #"spotify": r"C:\Users\YourUsername\AppData\Roaming\Spotify\Spotify.exe",
        "file manager": r"C:\Windows\explorer.exe",
        "cmd": r"C:\Windows\System32\cmd.exe",
        "control panel": r"C:\Windows\System32\\control.exe",
        "paint": r"C:\Windows\System32\mspaint.exe",
        "word": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
        "excel": r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE",
        "vs code":r"C:\Users\YourUsername\AppData\Local\Programs\Microsoft VS Code\Code.exe",
        "task manager":r"C:\Windows\System32\Taskmgr.exe",
        "youtube": r"https://www.youtube.com",
        "spotify": r"https://open.spotify.com/track/1nYeVF5vIBxMxfPoL0SIzN",
        "whatsapp": r"https://web.whatsapp.com"
    }

    # 🎤 Speak to search on YouTube
    if query.startswith("search"):
        search_query = query.replace("search", "").strip()
        youtube_url = f"https://www.youtube.com/results?search_query={search_query.replace(' ', '+')}"
        os.system(f'start {youtube_url}')
        speak(f"Searching YouTube for {search_query}")
        return

    # 🧠 Open known applications
    if query in app_paths:
        os.system('start "" "' + app_paths[query] + '"')
        speak(f"Opening {query}")
    else:
        speak("Sorry, I couldn't find that application.")


