# pip install pyaudio

import pyttsx3 #pip install pyttsx3
import speech_recognition as sr
import sounddevice as sd
import numpy as np #pip install speechRecognition
import datetime
import time
import wikipedia #pip install wikipedia
import webbrowser
import os
import smtplib


def speak(audio):
    
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
# print(voices[1].id)
    engine.setProperty('voice', voices[0].id)

    engine.setProperty('rate', 170)
    engine.setProperty('volume', 1)

    engine.say(audio)
    engine.runAndWait()
#speak("Voice test successful")


    #time.sleep(1)


def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning! I am Jarvis Sir. Please tell me how may I help you")

    elif hour>=12 and hour<18:
        speak("Assalamualikum warahematullahi wabarakatuh! I am Jarvis Ma'am. Please tell me how may I help you")   

    else:
        speak("Good Evening!")  

        speak("I am Jarvis Sir. Please tell me how may I help you")       

def takeCommand():
    #It takes microphone input from the user and returns string output

    r = sr.Recognizer()

    print("Listening...")

    fs = 44100
    seconds = 3

    recording = sd.rec(
        int(seconds * fs),
        samplerate=fs,
        channels=1,
        dtype='int16'
    )

    sd.wait()

    audio = sr.AudioData(
        recording.tobytes(),
        fs,
        2
    )

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')

        print(f"User said: {query}\n")
        return query

    except Exception as e:
        print("Say that again please...")
        return ""

def sendEmail(to, content):
    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.ehlo()
    server.starttls()
    server.login('youremail@gmail.com', 'your-password')
    server.sendmail('youremail@gmail.com', to, content)
    server.close()

if __name__ == "__main__":
    #speak("Testing text to speech")
    wishMe()
    while True:
    # if 1:
        query = takeCommand()
        if query:
           query = query.lower()
        else:
            continue

        # Logic for executing tasks based on query
        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        elif 'open youtube' in query:
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            webbrowser.open("google.com")

        elif 'open stackoverflow' in query:
            webbrowser.open("stackoverflow.com")   


        elif 'play nasheed' in query:
            music_dir = r'C:\Users\basha\OneDrive\Desktop\Nasheed.mp4'
            #songs = os.listdir(music_dir)
            print('songs')    
            #os.startfile(os.path.join(music_dir, songs[0]))
            os.startfile(music_dir)

        elif 'the time' in query:
            #speak(f"Sir, the time is {strTime}")
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            print("Time block executed")
            print(strTime)
            speak("Sir, the time is"+ strTime)
        elif 'What is today\'s date' in query:
            strTime = datetime.datetime.now().strftime("%B %m, %Y")
            print(strTime)
            speak("Sir, Todays date is"+ strTime)

        elif 'open code' in query:
            codePath = "C:\\Users\\basha\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)

        elif 'email to Inayat' in query:
            try:
                speak("What should I say?")
                content = takeCommand()
                to = "inaayat492001@gmail.com"    
                sendEmail(to, content)
                speak("Email has been sent!")
            except Exception as e:
                print(e)
                speak("Sorry my friend inayat bhai. I am not able to send this email")    
        else:
            print("No query matched")
