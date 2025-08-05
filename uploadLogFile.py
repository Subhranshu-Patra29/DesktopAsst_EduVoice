# --------------------------------------------------------------------------------------------------------
#                                         IMPORTING LIBRARIES

import pyrebase
from datetime import datetime

# --------------------------------------------------------------------------------------------------------

def connect_to_firebase():
    firebaseConfig = {
        "apiKey": "AIzaSyAboBophk8DAJBXmn4ltGZyGlYZnRqEpXQ",
        "authDomain": "keylogger-e4335.firebaseapp.com",
        "databaseURL": "https://keylogger-e4335-default-rtdb.asia-southeast1.firebasedatabase.app",
        "projectId": "keylogger-e4335",
        "storageBucket": "keylogger-e4335.appspot.com",
        "messagingSenderId": "880295281065",
        "appId": "1:880295281065:web:e7a9354d6f285e2584c4b8",
        "measurementId": "G-QCSESEZ0Q1"
}

    firebase = pyrebase.initialize_app(firebaseConfig)
    storage = firebase.storage()
    
    return storage

def upload(storage, path_on_system):

    name, ext = path_on_system.rsplit(".", 1)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{name}_{timestamp}.{ext}"

    path_on_cloud = "EduVoice/Assistant Logs/" + filename
    storage.child(path_on_cloud).put(path_on_system)

'''    
storage = connect_to_firebase()
# path_on_system = "assistant.log"
path_on_system = "example.txt"
upload(storage, path_on_system)
'''