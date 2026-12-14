import tkinter as tk
import threading
import speech_recognition as sr
import pyttsx3
import math
import time
from commands import execute_command

engine = pyttsx3.init()

running = True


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
        return ""


def assistant_loop():

    while True:

        command = listen()

        if command == "":
            continue

        if "stop" in command:
            speak("Stopping assistant")
            break

        execute_command(command)


# -----------------------------
# WAVE ANIMATION
# -----------------------------

wave_lines = []
phase = 0


def animate_wave():
    global phase

    canvas.delete("wave")

    width = 400
    height = 60
    mid = 30

    for x in range(0, width, 4):

        y = mid + math.sin((x + phase) * 0.05) * 15

        canvas.create_line(
            x,
            y,
            x + 4,
            mid,
            fill="#3ad7ff",
            width=3,
            tags="wave"
        )

    phase += 8

    root.after(50, animate_wave)


# -----------------------------
# START ASSISTANT
# -----------------------------

def start_assistant():
    threading.Thread(target=assistant_loop).start()


# -----------------------------
# UI
# -----------------------------

root = tk.Tk()
root.title("Trikuu AI")

root.configure(bg="#1f1f1f")

root.geometry("400x300")

canvas = tk.Canvas(
    root,
    width=400,
    height=300,
    bg="#1f1f1f",
    highlightthickness=0
)

canvas.pack()

# mic icon
canvas.create_text(
    200,
    120,
    text="🎤",
    font=("Arial", 60),
    fill="white"
)

# wave area
wave_frame = canvas.create_rectangle(
    0,
    200,
    400,
    260,
    fill="#1f1f1f",
    outline=""
)

animate_wave()

# start assistant
threading.Thread(target=start_assistant).start()

root.mainloop()