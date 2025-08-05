# ---------------------------------------------------------------------------------------

import wikipedia
import voice_op as vop
import voice_in as vin

# ---------------------------------------------------------------------------------------

def wikipedia_func():
    vop.speak("what should I search in wikipedia?")
    query = vin.takeCommand().lower()
    vop.speak('Searching Wikipedia...')
    results = wikipedia.summary(query, sentences=2)
    vop.speak("According to Wikipedia")
    print(results)
    vop.speak(results)