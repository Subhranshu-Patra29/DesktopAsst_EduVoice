from gtts import gTTS
from googletrans import Translator
import os
import pygame
from playsound import playsound
import logging

# --------------------------------------------------------------------------
# Func to speak in hindi when hindi text is passed as parameter
# --------------------------------------------------------------------------

def speak_hindi_text(text):
    try:
        # Convert text to speech in Hindi
        tts = gTTS(text=text, lang='hi')
        filename = "response123.mp3"
        tts.save(filename)

        # Play the generated audio
        playsound(filename)

        # Remove the audio file after playing
        os.remove(filename)
    except Exception as e:
        print(f"Error in speak_hindi: {e}")

# --------------------------------------------------------------------------
# Func to speak in hindi when hindi audio file is passed as parameter
# --------------------------------------------------------------------------

def speak_hindi(audio_file):
    pygame.mixer.init()
    try:
        pygame.mixer.music.load(audio_file)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            continue
    except Exception as e:
        print(f"Error in speak_hindi: {e}")
    finally:
        pygame.mixer.quit()


# --------------------------------------------------------------------------
# Func to speak in hindi when english text is passed as parameter
# --------------------------------------------------------------------------

def speak_hindi_after_translation(content, fromlang, tolang):
    try:
        # Initialize the translator
        translator = Translator()

        translated_content = translator.translate(content, src=fromlang, dest=tolang)
        logging.info(f"Successfully Translated content")
        tts = gTTS(text=translated_content.text, lang='hi')
        tts.save("response.mp3")
        speak_hindi("response.mp3")
        os.remove("response.mp3")

    except Exception as e:
        logging.error(f"Some error occured while translating content: {e}")
