import os
import ctypes
import sys


os.environ["ALSA_NO_WARN"] = "1"


try:
    from ctypes import CFUNCTYPE, c_char_p
    ERROR_HANDLER_FUNC = CFUNCTYPE(None, c_char_p)

    def py_error_handler(filename):
        pass

    c_error_handler = ERROR_HANDLER_FUNC(py_error_handler)
    asound = ctypes.cdll.LoadLibrary("libasound.so")
    asound.snd_lib_error_set_handler(c_error_handler)
except:
    pass


sys.stderr = open(os.devnull, 'w')
import sys, os
sys.stderr = open(os.devnull, 'w')
import os
os.environ["PULSE_SERVER"] = "127.0.0.1"
import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import pyaudio
from openai import OpenAI


recognizer= sr.Recognizer()
engine = pyttsx3.init(driverName='espeak')

def speak(text):
    engine.say(text)
    engine.runAndWait()
   
def aiprocessor(command):
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
   
    completion = client.chat.completions.create(model="gpt-4", messages=[ {"role": "system", "content": "You are a skilled virtual assistant named Jarvis like Alexa. You can help with any task."},
        {"role": "user", "content": command}
    ]
    )
    return completion.choices[0].message.content
    
def processcommand(command):
    if "open google" in command.lower():
        webbrowser.open("https://google.com")
    elif "open chrome" in command.lower():
        webbrowser.open("https://chrome.com") 
    elif "open whatsapp" in command.lower():
        webbrowser.open("https://whatsapp.com")     
    elif "open instagram" in command.lower():
        webbrowser.open("https://instagram.com")     
    elif "open facebook" in command.lower():
        webbrowser.open("https://facebook.com") 
    elif "open youtube" in command.lower():
        webbrowser.open("https://youtube.com")    
    elif "open linkedin" in command.lower():
        webbrowser.open("https://linkedin.com")    
    elif "play music" in command.lower():
             speak("playing music")
             for song in musiclibrary.music:
                   webbrowser.open(musiclibrary.music[song])
                   speak("playing" + song)
                   break 
    else:
          pass         
               
if __name__=="__main__":
    speak("Initializing Jarvis.....") 
       
    while True:
         r=sr.Recognizer()
         
         
         print("recoganinsing....")    
         
         try:
             with sr.Microphone() as source:
                 print("listening...")
                 audio=r.listen(source , timeout=4 , phrase_time_limit=2)
             word=r.recognize_google(audio)
             
             if(word.lower()=="jarvis"):
                 speak("Yaa")
                 with sr.Microphone() as source:
                      print("Jarvis active...")
                      audio=r.listen(source , timeout=2 , phrase_time_limit=2)
                      command=r.recognize_google(audio)
                      
                      processcommand(command)
         
         except Exception as e:  
                print("error;{0}",format(e))             
                 