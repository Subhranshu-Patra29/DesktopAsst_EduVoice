# ---------------------------------------------------------------------------------------

import os
import subprocess
import pyautogui

import voice_in as vin
import voice_op as vop

# ---------------------------------------------------------------------------------------

def open_notepad():
    subprocess.Popen("notepad.exe")
    vop.speak("Notepad is now open.")

def close_notepad():
    os.system("taskkill /f /im notepad.exe")
    
def write_notepad():
    subprocess.Popen("notepad.exe")
    vop.speak("what should I write in notepad?")
    qry = vin.takeCommand().lower()
    pyautogui.write(f"{qry}")

def type(query):
    query = query.replace("type", "")
    pyautogui.write(f"{query}")