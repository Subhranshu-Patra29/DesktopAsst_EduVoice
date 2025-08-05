# ---------------------------------------------------------------------------------------

import os
import json

import voice_in as vin
import voice_op as vop
import voice_op_hindi as voph
import readFileContents as rf

# ---------------------------------------------------------------------------------------

def play_audio():
    audio_dir = "res\\Audio"
    audio_notes = os.listdir(audio_dir)
    vop.speak("Please tell me the name of the audio file you want to play.")
    audio_name = vin.takeCommand().lower()  # Takes voice input from the user
    for audio in audio_notes:
        if audio_name in audio.lower():
            vop.speak(f"Playing {audio_name}")
            os.startfile(os.path.join(audio_dir, audio))
            break
    else:
        vop.speak(f"Sorry, I could not find the audio named {audio_name}.")

def play_video():
    npath = "res\\Video"
    videos = os.listdir(npath)
    vop.speak("Please tell me the name of the video you want to play.")
    video_name = vin.takeCommand().lower()  # Takes voice input from the user
    for video in videos:
        if video_name in video.lower():
            os.startfile(os.path.join(npath, video))
            vop.speak(f"Playing {video_name}")
            break
    else:
        vop.speak(f"Sorry, I could not find the video named {video_name}.")
        

def open_file():
    file_directory = "res\\Ebooks"
    files = os.listdir(file_directory)
    vop.speak("Please tell me the name of the file you want to open.")
    file_name = vin.takeCommand().lower()  # Takes voice input from the user
    for file in files:
        if file_name in file.lower():
            vop.speak(f"Opening {file_name}")
            file_path = os.path.join(file_directory, file)
            os.startfile(file_path)  # Open the file

            # Read the contents of the file
            readFile(file, file_name, file_path)

            break
    else:
        vop.speak(f"Sorry, I could not find the file named {file_name}.")

def readFile(file, file_name, file_path):

    # Check the preferred language of the user
    # Reading from the JSON file
    with open("variables.json", "r") as f:
        data = json.load(f)

    lang = data["language"]

    # Check file extension and read contents
    if file.endswith('.txt'):
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        vop.speak("Starting to read out the contents of the text file.")

        if lang.lower() == 'english':
            vop.speak(content)
        else:
            chunks = chunk_text(content)
            for i in chunks:
                voph.speak_hindi_after_translation(i, "en", "hi")

    elif file.endswith('.docx'):
        content = rf.read_docx(file_path)
        vop.speak("Starting to read out the contents of the doc file.")
        
        if lang.lower() == 'english':
            vop.speak(content)
        else:
            chunks = chunk_text(content)
            for i in chunks:
                voph.speak_hindi_after_translation(i, "en", "hi")

    elif file.endswith('.pdf'):
        content = rf.read_pdf(file_path)
        vop.speak("Starting to read out the contents of the PDF file.")
        if lang.lower() == 'english':
            vop.speak(content)
        else:
            chunks = chunk_text(content)
            for i in chunks:
                voph.speak_hindi_after_translation(i, "en", "hi")

    else:
        vop.speak(f"I can only read text, Word, and PDF files. The file {file_name} has been opened.")

def chunk_text(text, chunk_size=70):
    # Break text into manageable chunks for translation
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]

def close_file():
    os.system("taskkill /f /im vlc.exe")