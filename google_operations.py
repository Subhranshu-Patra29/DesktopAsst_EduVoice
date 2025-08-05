# ---------------------------------------------------------------------------------------

import os
import wikipedia
import webbrowser
import pywhatkit as kit

import voice_op as vop
import voice_in as vin

# ---------------------------------------------------------------------------------------

def open_google():
    vop.speak("what should I search ?")
    qry = vin.takeCommand().lower()
    webbrowser.open(f"{qry}")
    results = wikipedia.summary(qry, sentences=2)
    vop.speak(results)
    
def search_yt(query):
    query = query.replace("search on youtube", "")
    vop.speak("Searching youtube about ", query)
    webbrowser.open(f"www.youtube.com/results?search_query={query}")

def open_yt():
    vop.speak("what you will like to watch ?")
    qrry = vin.takeCommand().lower()
    kit.playonyt(f"{qrry}")

def close_browser():
    os.system("taskkill /f /im msedge.exe")