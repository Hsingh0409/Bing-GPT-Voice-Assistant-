#Import the necessary libraries
!pip install openai
!pip install SpeechRecognition
!pip install pyttsx3
!pip install pyaudio
import pyaudio
import openai
import speech_recognition as sr
import pyttsx3

#Initialize the text-to-speech engine:
engine = pyttsx3.init()
#Set up the OpenAI API key:
openai.api_key = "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"
# Function to listen to user's voice input
def listen():
   r = sr.Recognizer() # Initialize recognizer
   with sr.Microphone() as source:
       print("Listening...")
       audio = r.listen(source)
       try:
           print("Recognizing...")
           query = r.recognize_google(audio, language='en-in') # Recognize speech
           print(f"User: {query}\n")
       except Exception:\
           print("Say that again please...")
       return "None"
       return query.lower() # Convert to lowercase

# Function to generate text response from Bing AI
def bing_ai(query):
   response = openai.Completion.create(\
       engine="text-davinci-002",
       prompt=query,
       temperature=0.5,\
       max_tokens=60,\
       top_p=1,\
       frequency_penalty=0.5,\
       presence_penalty=0
   )
   return response.choices[0].text # Return AI's response
    
    #Create a function for voice output:
def speak(text):
    engine.say(text)
    engine.runAndWait()
   
   #Create a function for Bing AI interaction:
def bing_ai(query):
    response = openai.Completion.create(
        engine="text-davinci-002",
        prompt=query,
        temperature=0.5,
        max_tokens=60,
        top_p=1,
        frequency_penalty=0.5,
        presence_penalty=0
    )
    return response.choices[0].text

#Create a function for GPT-3.5-Turbo interaction:
def gpt_turbo(query):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": query}
        ],
        temperature=0.5,
        max_tokens=60,
        top_p=1,
        frequency_penalty=0.5,
        presence_penalty=0
    )
    return response.choices[0].message.content

#Create a function to handle the wake words:
def handle_wake_words(query):
    wake_words = ["bing", "gpt"]
    if any(word in query for word in wake_words):
        return query
    else:
        return None
    
    #Continuously take voice input and process it based on the wake words:
while True:
    query = listen()
    if query == "none":
        continue

    wake_word_query = handle_wake_words(query)
    if wake_word_query:
        response = None
        if "bing" in wake_word_query:
            response = bing_ai(wake_word_query.replace("bing", ""))
        elif "gpt" in wake_word_query:
            response = gpt_turbo(wake_word_query.replace("gpt", ""))

        if response:
            speak(response)
