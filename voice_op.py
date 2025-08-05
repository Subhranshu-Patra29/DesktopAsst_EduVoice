# ---------------------------------------------------------------------------------------

import pyttsx3 # text to speech library
import sys

# ---------------------------------------------------------------------------------------

# Initial Setup
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.setProperty('rate', 150)

# Function to give audio feedback
def speak(audio):
    engine.say(audio)
    engine.runAndWait()

if __name__ == "__main__":
    # Read input from Java
    prompt = sys.stdin.read().strip()
    speak(prompt)