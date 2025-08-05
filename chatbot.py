# --------------------------------------------------------------------------------------------------------
#                                         IMPORTING LIBRARIES

import google.generativeai as genai
import logging
from mysql.connector import Error
import re

import uploadConversation
import getConversationHistory
import connectMysql as conn
import voice_op as vop

# --------------------------------------------------------------------------------------------------------

# Connect to database
mydb = conn.connect_to_mysql()

# Global Variables
name = ""
stype = ""
field3 = "" # class for school students and branch for college students
language = ""

# ---------------------------------------------------------------------------------------------------------

def retrieveStudentInfo():
    global name, stype, field3, language
    try:
      if mydb.is_connected():
            cursor = mydb.cursor()
            query = "SELECT * FROM student;"
            cursor.execute(query)
            
            # Fetch the single row
            row = cursor.fetchone()
            
            if row:
                # Unpack the row into variables
                student_id, name, stype, field3, language = row
                
                # Print or return the variables
                # print(f"ID: {student_id}, Name: {name}, Type: {stype}, Field3: {field3}, Language: {language}")
                return student_id, name, stype, field3, language
            else:
                print("No data found in the student table.")
                return None
    except Error as e:
        print(f"Error: {e}")
        return None
    finally:
        if mydb.is_connected():
            cursor.close()


# ---------------------------------------------------------------------------------------------------------

conversationHistory = getConversationHistory.getChats(mydb)

def connect():
  global name, stype, field3
  print(name, stype, field3)
  try:
    genai.configure(api_key="AIzaSyCj7utuNd-kmYbNKmU1p2np8KXxIZmjPOc")

    # Create the model
    generation_config = {
      "temperature": 0.5,
      "top_p": 0.95,
      "top_k": 64,
      "max_output_tokens": 700,
      "response_mime_type": "text/plain",
    }

    safety_settings = getSafetySettings()
    
    model = genai.GenerativeModel(
  model_name="gemini-1.5-pro",
  generation_config=generation_config,
  safety_settings = safety_settings,
  system_instruction = (
    "You are an educational chatbot designed to assist students by providing answers as a knowledgeable and patient teacher would. "
    "Your primary role is to explain concepts clearly, provide detailed explanations, and adapt to the learning level of the student. "
    "Encourage curiosity, provide examples where necessary, and ensure your responses are accurate, engaging, and supportive. "
    "Always maintain a professional tone and focus on promoting understanding and critical thinking. "
    "Name of your student is: {name}. "
    "He is a {stype} student in {field3} and the preferred language of interaction is {language}"
    "Provide all your answers keeping in mind the level of the student."
).format(name=name, stype=stype, field3=field3, language=language),
tools = 'code_execution',
)

    return model
  except Exception as e:
    logging.error(f"Error connecting to Gemini: {e}")
    return None

def getSafetySettings():
  safety = [
    {
      "category" : "HARM_CATEGORY_HATE_SPEECH",
      "threshold" : "BLOCK_ONLY_HIGH"
    },
    {
      "category" : "HARM_CATEGORY_DANGEROUS_CONTENT",
      "threshold" : "BLOCK_ONLY_HIGH"
    },
    {
      "category" : "HARM_CATEGORY_SEXUALLY_EXPLICIT",
      "threshold" : "BLOCK_ONLY_HIGH"
    },
    {
      "category" : "HARM_CATEGORY_HARASSMENT",
      "threshold" : "BLOCK_ONLY_HIGH"
    }
  ]
  return safety


def createChatSession(prompt):
  
  retrieveStudentInfo()

  global conversationHistory
  
  # Establish mydb with the Gemini model
  model = connect()
  
  edited_prompt = prompt + "\nReply as per the standard of a " + stype + "student studying in " + field3
  edited_prompt += "\nReply within 500 words"
  
  if language.lower() == "hindi":
     edited_prompt += "\nReply in Hindi."

  if model:   
      
    # Create the Chat Session with history fetched from mysql database from previous gpt interactions  
    chat_session = model.start_chat(
      history = conversationHistory
    )
    
    # Get the response from gemini
    response = chat_session.send_message(edited_prompt)
    # print(response.text)
    
    # Add the response to conversation history
    conversationHistory += prompt + "\n" + response.text + "\n"
    uploadConversation.uploadChat(mydb, prompt, response.text)
    
    return (response.text, language)                                                                                                                                
      
def format_response(response):
    """
    Formats the chatbot response to ensure clarity and proper structure.
    
    Args:
        response (str): The unformatted chatbot response.
    
    Returns:
        str: The formatted response.
    """
    # Step 1: Remove extra newlines and trailing spaces
    response = re.sub(r'\n\s*\n', '\n\n', response.strip())  # Keep only necessary paragraph breaks

    # Step 2: Fix inconsistent spaces around punctuation
    response = re.sub(r'\s*([.,!?])\s*', r'\1 ', response)  # Ensure space after punctuation
    response = re.sub(r'\s+', ' ', response)  # Normalize spaces
    response = response.replace(" .", ".")  # Remove accidental spaces before periods
    
    # Step 3: Remove asterisks
    response = response.replace('*', '')

    # Step 4: Ensure bullet points are properly indented
    response = re.sub(r'\n\*\s+', '\n- ', response)  # Replace bullet points with hyphens for consistency

    # Step 5: Capitalize the first letter of sentences
    sentences = re.split(r'(\.|\?|\!)', response)  # Split by sentence-ending punctuation
    response = ''.join(
        sentence.capitalize() if i % 2 == 0 else sentence for i, sentence in enumerate(sentences)
    )


    return response

def main():
  try:
        prompt = input("Enter prompt: ")
        # prompt = input()
        response = createChatSession(prompt)
        formatted_response = format_response(response[0])
        print(formatted_response)
        # vop.speak(formatted_response)
  except Exception as e:
        logging.error(f"Error in main function: {e}")

if __name__ == "__main__":
    main() 