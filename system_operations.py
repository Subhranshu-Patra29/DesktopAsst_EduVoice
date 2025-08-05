# ---------------------------------------------------------------------------------------

import os
import cv2
import datetime
import pyautogui

import voice_op as vop

# ---------------------------------------------------------------------------------------

def shut_down():
    os.system("shutdown /s /t 5")

def restart():
    os.system("shutdown /r /t 5")
     
def lock():
    os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
      
def open_cmd():
    os.system("start cmd")
      
def close_cmd():
    os.system("taskkill /f /im cmd.exe")
       
def volup():
    for _ in range(10):
        pyautogui.press("volumeup")

def voldown():
    for _ in range(10):
        pyautogui.press("volumedown")

def vol0():
    pyautogui.press("volumemute")
        
def refresh():
    pyautogui.moveTo(1551, 551, 2)
    pyautogui.click(x=1551, y=551, clicks=1, interval=0, button='right')
    pyautogui.moveTo(1620, 667, 1)
    pyautogui.click(x=1620, y=667, clicks=1, interval=0, button='left')
    
def scrolldown():
    pyautogui.scroll(1000)

def scrollup():
    pyautogui.scroll(-1000)

def open_camera():
    cap = cv2.VideoCapture(0)
    while True:
        ret, img = cap.read()
        cv2.imshow('webcam', img)
        k = cv2.waitKey(50)
        if k == 27:
            break
    cap.release()
    cv2.destroyAllWindows()

def take_ss():
    # Get the current date and time
    now = datetime.datetime.now()

    # Format the date and time to be used in the filename
    formatted_now = now.strftime("%Y-%m-%d_%H-%M-%S")

    # Define the filename with the formatted date and time
    name = f"screenshot_{formatted_now}.png"

    img = pyautogui.screenshot()
    img.save(f"res\\Photos\\{name}.png")
    vop.speak("screenshot saved")