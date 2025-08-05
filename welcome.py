# ---------------------------------------------------------------------------------------

import datetime
import voice_op as vop

# ---------------------------------------------------------------------------------------

# Function to greet user when program starts
def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        vop.speak("Good Morning!")
    elif hour >= 12 and hour < 18:
        vop.speak("Good Afternoon!")
    else:
        vop.speak("Good Evening!")

    vop.speak("Ready To Comply. What can I do for you ?")