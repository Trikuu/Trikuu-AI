import speech_recognition as sr
import pyttsx3
from commands import execute_command
import time

engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()


def listen():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        command = command.lower()
        print("You said:", command)
        return command

    except:
        print("Could not understand")
        return ""


def wait_for_start():
    while True:
        command = listen()

        if "start" in command:
            print("Assistant activated")
            speak("Assistant activated")
            return


# Main program
while True:

    print("Say 'start' to activate assistant")

    wait_for_start()

    while True:

        command = listen()

        if "stop" in command:
            print("Assistant stopped")
            speak("Stopping assistant")
            break

        execute_command(command)

    time.sleep(1)