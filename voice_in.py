# ---------------------------------------------------------------------------------------

import speech_recognition as sr
import voice_op as vop

# ---------------------------------------------------------------------------------------

# Function to record audio input from user
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language='en-in')
            print(f"User said: {query}\n")
        except Exception as e:
            vop.speak("Say that again please...")
            return takeCommand()
        return query