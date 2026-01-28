import pyttsx3
import speech_recognition as sr
import eel

from engine.features import google_search, tell_date, tell_time


def speak(text):
    engine = pyttsx3.init('sapi5')
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[1].id)
    engine.setProperty('rate', 174)
    print(voices)
    engine.say(text)
    engine.runAndWait()

def takecommand():

    r = sr.Recognizer()
    with sr. Microphone () as source:
        print("I'm Listening...")
        eel.DisplayMessage("I'm Listening...")
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source, timeout=10,phrase_time_limit=6)
    ...
    try:
        print('Recognizing...')
        eel.DisplayMessage("Recognizing...")
        query = r.recognize_google(audio, language = 'en-IN')
        print(f"User said: {query}\n")
        eel.DisplayMessage(query)
        speak(query)
        eel.ShowHood()
    except Exception as e:
        return ""
    return query.lower()
#text=takecommand()
#speak=(text)

@eel.expose
def takeallCommands():
   query = takecommand() 
   print(query)
   if "open" in query:
       from engine.features import openCommand
       openCommand(query)
      # print("I'm Opening...")
   else:
        print("I'm not sure what to do.")
        return ""
   







