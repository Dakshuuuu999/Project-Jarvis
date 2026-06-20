
import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
import pywhatkit
import os

r = sr.Recognizer()
r.energy_threshold = 300
r.dynamic_energy_threshold = True
engine = pyttsx3.init()
newsapi = "c5d61576dc9245bcabb488e696756d55"

def speak(text):
    engine.stop()
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open chatgpt" in c.lower() or "open chat gpt" in c.lower():
        webbrowser.open("https://chatgpt.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif "open youtube music" in c.lower() or "open youtubemusic" in c.lower() or "open yt music" in c.lower():
        webbrowser.open("https://music.youtube.com")
    #Play Music
    elif c.lower().startswith("play"):
        song = c[5:].strip()

        speak(f"Playing {song}")
        pywhatkit.playonyt(song)
    #Tell Date & Time
    elif "time" in c.lower():
        current_time = datetime.now().strftime("%I:%M %p")
        speak(current_time)

if __name__== "__main__":
    speak("Initializing Jarvis....")
    while True:
        #Listen for the wake word "Jarvis"
        # obtain audio from the microphone
        
        
        print("Recognizing...")
        try:
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source, duration=1)
                print("Listening....")
                audio = r.listen(source,timeout=2,phrase_time_limit=1)
                word = r.recognize_google(audio)
                print("Heard:", word)
                if "jarvis" in word.lower():
                    speak("Yes Sir..")
                #Listen To Command
                with sr.Microphone() as source:
                    print("Jarvis Active....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)

                    processCommand(command)


        except Exception as e:
            print("Error; {0}".format(e))

#Tell date&time
from datetime import datetime

