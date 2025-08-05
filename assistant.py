# ---------------------------------------------------------------------------------------
            # VOICE ASSISTANT
# ---------------------------------------------------------------------------------------

            # IMPORTING LIBRARIES
from __future__ import with_statement
import speech_recognition as sr
from datetime import datetime
import sys
import logging
import threading
from gtts import gTTS
import os
import time

import assistant_gui
import collectStudentInfo
import voice_op as vop
import voice_op_hindi as voph
import welcome
import voice_in as vin
import wiki
import google_operations as gop
import fileOperations as file
import notes
import system_operations as sysop
import chatbot
import uploadLogFile

# ---------------------------------------------------------------------------------------
def setup():

    # ------------------------------------------
    # SETTING UP LOGGING
    # ------------------------------------------

    logging.basicConfig(
        filename='assistant.log',
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )

    # ------------------------------------------
    # Start GUI
    # ------------------------------------------

    try:
        assistant_gui.start_animated_character("res\\assistant2.gif")
        logging.info("GUI started successfully.")
    except Exception as e:
        logging.error(f"Failed to start GUI: {e}")

    # ------------------------------------------
    # GREET USER
    # ------------------------------------------

    try:
        # Greet the user - welcome.py
        welcome.wishMe()
        logging.info("Greeting the user.")
    except Exception as e:
        logging.error(f"Error during greeting: {e}") 
# ---------------------------------------------------------------------------------------

def asst():
    
    while True:
        try:
            query = vin.takeCommand().lower()
            logging.info(f"User query: {query}")
        except Exception as e:
            logging.error(f"Error in capturing user command: {e}")
            vop.speak("Sorry, I couldn't hear you clearly. Please try again.")
            continue

        try:
            # ------------------------------------------
            # CHATBOT
            # ------------------------------------------

            if 'ask chatbot' in query:
                try:
                    vop.speak("What do you want to ask to chatbot? Enter prompt: ")
                    prompt = vin.takeCommand().lower()
                    response = chatbot.createChatSession(prompt)
                    print(response)
                    logging.info(f"Chatbot doubt clearing successful.")

                    if response[1] == 'hindi':
                        tts = gTTS(text=response[0], lang='hi')
                        tts.save("response.mp3")
                        voph.speak_hindi_text("आपका उत्तर तैयार किया जा रहा है। कृपया प्रतीक्षा करें।")
                        voph.speak_hindi("response.mp3")
                        os.remove("response.mp3")
                    else:
                        vop.speak(response[0])

                except Exception as e:
                    logging.error(f"Some error occured while connecting to chatbot: {e}")
                    vop.speak("Some error occured while connecting to chatbot.")
                    
            # ------------------------------------------
            # SEARCH IN WIKIPEDIA
            # ------------------------------------------

            if 'wikipedia' in query:
                try:
                    wiki.wikipedia_func()
                    logging.info("Wikipedia search executed successfully.")
                except Exception as e:
                    logging.error(f"Error in Wikipedia search: {e}")
                    vop.speak("I encountered an error while searching Wikipedia. Please try again.")

            # ------------------------------------------
            # SEARCH IN YOUTUBE
            # ------------------------------------------

            elif 'search on youtube' in query:
                try:
                    gop.search_yt(query)
                    logging.info("YouTube search executed successfully.")
                except Exception as e:
                    logging.error(f"Error in YouTube search: {e}")
                    vop.speak("I encountered an error while searching YouTube. Please try again.")

            elif 'open youtube' in query:
                try:
                    gop.open_yt()
                    logging.info("YouTube opened successfully.")
                except Exception as e:
                    logging.error(f"Error in opening YouTube: {e}")
                    vop.speak("I encountered an error while opening YouTube. Please try again.")

            # ------------------------------------------
            # SEARCH GOOGLE
            # ------------------------------------------

            elif 'open google' in query:
                try:
                    gop.open_google()
                    logging.info("Google opened successfully.")
                except Exception as e:
                    logging.error(f"Error in opening Google: {e}")
                    vop.speak("I encountered an error while opening Google. Please try again.")

            # ------------------------------------------
            # OPEN AUDIO FILES
            # ------------------------------------------

            elif 'play audio' in query:
                try:
                    file.play_audio()
                    logging.info("Audio played successfully.")
                except Exception as e:
                    logging.error(f"Error in playing audio: {e}")
                    vop.speak("I couldn't play the audio file. Please try again.")
            
            # ------------------------------------------
            # OPEN VIDEO FILES
            # ------------------------------------------

            elif 'play video' in query:
                try:
                    file.play_video()
                    logging.info("Video played successfully.")
                except Exception as e:
                    logging.error(f"Error in playing video: {e}")
                    vop.speak("I couldn't play the video file. Please try again.")
            
            # ------------------------------------------
            # OPEN TEXT, WORD & PDF FILES
            # READ OUT LOUD CONTENTS OF FILE
            # ------------------------------------------

            elif 'open file' in query:
                file.open_file()
        
            # ------------------------------------------
            # TAKE NOTES
            # ------------------------------------------

            elif "open notepad" in query:
                try:
                    notes.open_notepad()
                    logging.info("Notepad opened successfully.")
                except Exception as e:
                    logging.error(f"Error in opening Notepad: {e}")
                    vop.speak("I couldn't open Notepad. Please try again.")

            elif "open notepad and write" in query:
                try:
                    notes.write_notepad()
                    logging.info("Wrote to Notepad successfully.")
                except Exception as e:
                    logging.error(f"Error in writing to Notepad: {e}")
                    vop.speak("I couldn't write to Notepad. Please try again.")

            elif 'type' in query:
                notes.type(query)

            # ------------------------------------------
            # CLOSE APPS
            # ------------------------------------------
            
            elif 'close browser' in query:
                try:
                    vop.speak("Closing Browser")
                    gop.close_browser()
                    logging.info("Browser closed successfully.")
                except Exception as e:
                    logging.error(f"Error in closing browser: {e}")
                    vop.speak("I couldn't close the browser. Please try again.")

            elif 'close video' in query:
                try:
                    file.close_file()
                    logging.info("Video closed successfully.")
                    vop.speak("Video closed successfully.")
                except Exception as e:
                    logging.error(f"Error in closing video: {e}")
                    vop.speak("I couldn't close the video file. Please try again.")

            elif 'close audio' in query:
                try:
                    file.close_file()
                    logging.info("Audio closed successfully.")
                    vop.speak("Audio closed successfully.")
                except Exception as e:
                    logging.error(f"Error in closing audio: {e}")
                    vop.speak("I couldn't close the audio file. Please try again.")

            elif "close notepad" in query:
                try:
                    notes.close_notepad()
                    logging.info("Notepad closed successfully.")
                    vop.speak("Notepad closed successfully.")
                except Exception as e:
                    logging.error(f"Error in closing Notepad: {e}")
                    vop.speak("I couldn't close Notepad. Please try again.")

            # ------------------------------------------
            # READ OUT TIME ON USER PROMPT
            # ------------------------------------------

            elif 'time' in query:
                try:
                    strTime = datetime.datetime.now().strftime("%H:%M:%S")
                    vop.speak(f"Sir, the time is {strTime}")
                    logging.info(f"Time reported: {strTime}")
                except Exception as e:
                    logging.error(f"Error in reporting time: {e}")
                    vop.speak("I couldn't fetch the time. Please try again.")
            
            # ------------------------------------------
            # NORMAL PC FUNCTIONS
            # ------------------------------------------

            elif "shut down the system" in query:
                vop.speak("Are you sure you want to shut down the system? Say 'yes' to confirm.")
                confirmation = vin.takeCommand().lower()
                if 'yes' in confirmation:
                    sysop.shut_down()
                else:
                    vop.speak("Shutdown canceled.")

            elif "restart the system" in query:
                vop.speak("Are you sure you want to restart the system? Say 'yes' to confirm.")
                confirmation = vin.takeCommand().lower()
                if 'yes' in confirmation:
                    sysop.shut_down()
                else:
                    vop.speak("Restart canceled.")

            elif "Lock the system" in query:
                sysop.lock()

            elif "open command prompt" in query:
                sysop.open_cmd()
                
            elif "close command prompt" in query:
                sysop.close_cmd()

            elif "volume up" in query:
                sysop.volup()
            
            elif "volume down" in query:
                sysop.voldown()
            
            elif "mute" in query:
                sysop.vol0()
                
            elif "refresh" in query:
                sysop.refresh()
            
            elif "scroll down" in query:
                sysop.scrolldown()

            elif "scroll up" in query:
                sysop.scrollup()

            elif "open camera" in query:
                sysop.open_camera()
            
            elif "take screenshot" in query:
                sysop.take_ss()

            # ------------------------------------------
            # PERFORM SIMPLE CALCULATIONS
            # ------------------------------------------

            elif "calculate" in query:
                try:
                    r = sr.Recognizer()
                    with sr.Microphone() as source:
                        vop.speak("Ready for calculation")
                        logging.info("Started listening for calculation.")
                        print("Listening...")
                        r.adjust_for_ambient_noise(source)
                        audio = r.listen(source)
                        calculation = r.recognize_google(audio)
                        print("User said:", calculation)
                        result = eval(calculation)
                        vop.speak(f"The result is {result}")
                        logging.info(f"Calculation result: {result}")
                except Exception as e:
                    logging.error(f"Error in performing calculation: {e}")
                    vop.speak("Sorry, I couldn't understand the calculation.")

            # ------------------------------------------
            # EXIT THE VOICE ASSISTANT
            # ------------------------------------------

            elif "go to sleep" in query:
                upload_log_file()
                vop.speak('Alright then, I am switching off.')
                logging.info("Assistant going to sleep.")
                sys.exit()

            elif 'exit' in query:
                logging.info("Exiting the assistant.")
                break

            # ------------------------------------------
            # GENERAL
            # ------------------------------------------

            elif "who are you" in query:
                try:
                    print('My Name Is Jarvis')
                    vop.speak('My Name Is Jarvis')
                    print('I can do everything my creator programmed me to do.')
                    vop.speak('I can do everything my creator programmed me to do.')
                    logging.info("Answered 'who are you' query.")
                except Exception as e:
                    logging.error(f"Error in 'who are you' response: {e}")

        except Exception as e:
            logging.error(f"Unhandled error: {e}")
            vop.speak("Something went wrong. Please try again.")

# ------------------------------------------
# FUNC. TO UPLOAD LOG FILE 
# ------------------------------------------

def upload_log_file():
        path_on_system = "assistant.log"
        try:
            timestamp = datetime.now().strftime("%Y/%m/%d_%H:%M:%S")
            storage = uploadLogFile.connect_to_firebase()
            uploadLogFile.upload(storage, path_on_system)
            logging.info(f"Uploaded assistant.log file at at {timestamp}")
        except Exception as e:
            logging.error(f"Error uploading log file: {e}")
        

# ------------------------------------------
# MAIN FUNCTION
# ------------------------------------------


if __name__ == "__main__":

    setup()

    try:
        # Collect information only for new user
        if collectStudentInfo.getStudent():
            collectStudentInfo.collectInfo()
            logging.info(f"User Information has been collected successfully.")
            vop.speak("All information about you has been collected. Please restart the personal assistant to start using it.")
            sys.exit(0)

        asst()
    except Exception as e:
        logging.error(f"Unhandled exception in main func: {e}")