# ---------------------------------------------------------------------------------------

import connectMysql as conn
import logging
from mysql.connector import Error
import json

import voice_in as vin
import voice_op as vop

# ---------------------------------------------------------------------------------------

mydb = conn.connect_to_mysql()

# ---------------------------------------------------------------------------------------

# Determine if student is already registered
def getStudent():
    try:
        query = "SELECT * FROM STUDENT"
        cursor = mydb.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()

        if len(rows) == 1:
            return False
        else:
            return True
    except Exception as e:
        logging.error("Error: {e}")
    finally:
        if cursor:
            cursor.close()
            
def collectInfo():

    try:
        logging.info(f"Starting to collect user information.")

        vop.speak("What is your name?")
        name = vin.takeCommand().lower()
        
        # Take user's preferred language as input
        vop.speak("Choose your preferred language - English or Hindi?")
        lang = vin.takeCommand().lower()

        while True:

            # Ask if the user is a school or college student
            vop.speak("Are you a school student or a college student?")
            # print("Are you a school student or a college student?")
            student_type = vin.takeCommand().lower()


            if "school" in student_type:
                vop.speak("Which class do you belong to?")
                # print("Which class do you belong to?")
                student_class = vin.takeCommand().lower()
                vop.speak(f"Great! You are a school student in {student_class}.")
                # print(f"Great! You are a school student in class {student_class}.")
                logging.info(f"User is a school student in {student_class}.")
                uploadInfo(name, lang, "school", student_class)
                break

            elif "college" in student_type:
                vop.speak("What is your specialization branch?")
                # print("What is your specialization branch?")
                branch = vin.takeCommand().lower()
                vop.speak(f"Awesome! You are a college student specializing in {branch}.")
                # print(f"Awesome! You are a college student specializing in {branch}.")
                logging.info(f"User is a college student specializing in {branch}.")
                uploadInfo(name, lang, "college", branch)
                break

            else:
                vop.speak("I couldn't understand. Please specify if you are a school or college student.")
                # print("I couldn't understand. Please specify if you are a school or college student.")
                logging.warning("User did not specify a valid student type. Going for re-execution.")
                continue

    except Exception as e:
        logging.error(f"Error in collectInfo: {e}")
        vop.speak("Sorry, something went wrong while collecting your information.")
        print("Sorry, something went wrong while collecting your information.")
        logging.info(f"Trying again to collect information.")
        collectInfo()
    
def uploadInfo(name, lang, stype, field3):
    mycursor = mydb.cursor()
    try:

        data = {
            "name" : name,
            "language" : lang,
            "student_type" : stype,
            "field3" : field3 # Class/branch
        }
        # Writing to a JSON file
        with open("variables.json", "w") as file:
            json.dump(data, file)

        logging.info(f"Uploading collected student data to MySQL.")
        # INSERTION QUERY
        query = "INSERT INTO STUDENT(NAME, STYPE, FIELD3, LANG) VALUES (%s, %s, %s, %s)"
        mycursor.execute(query, (name, stype, field3, lang))
        mydb.commit()
    except Error as error:
        logging.error(f"Some error occured while uploading student data: {error}")
        print(error)