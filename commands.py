import webbrowser
import os
import pyautogui
import pywhatkit
import datetime


def execute_command(command):

    command = command.lower()
    print("Executing:", command)

    # OPEN GOOGLE
    if "google" in command:
        print("Opening Google...")
        webbrowser.open("https://www.google.com")

    # OPEN YOUTUBE
    elif "youtube" in command:
        print("Opening YouTube...")
        webbrowser.open("https://www.youtube.com")

    # OPEN CHATGPT
    elif "chat" in command and "gpt" in command:
        print("Opening ChatGPT...")
        webbrowser.open("https://chat.openai.com")

    # OPEN GITAM
    elif "gitam" in command:
        print("Opening Gitam website...")
        webbrowser.open("https://www.gitam.edu")

    # OPEN SPOTIFY
    elif "spotify" in command:
        print("Opening Spotify...")
        os.system("start spotify")

    # PLAY MUSIC FROM YOUTUBE
    elif "play" in command:
        song = command.replace("play", "")
        print("Playing", song)
        pywhatkit.playonyt(song)

    # TAKE SCREENSHOT
    elif "screenshot" in command:
        print("Taking screenshot...")
        img = pyautogui.screenshot()
        filename = "screenshot_" + datetime.datetime.now().strftime("%H%M%S") + ".png"
        img.save(filename)
        print("Screenshot saved as", filename)

    # CLOSE TAB OR WINDOW
    elif "close tab" in command or "close window" in command:
        print("Closing window...")
        pyautogui.hotkey("alt", "f4")
    elif "discord" in command:
        print("Opening Discord...")
        import os
        os.system(r"C:\Users\chait\AppData\Local\Discord\Update.exe --processStart Discord.exe")  
    elif "whatsapp" in command:
        print("Opening WhatsApp...")
        import os
        os.system("start whatsapp:")    

    # VOLUME UP
    elif "volume up" in command:
        print("Increasing volume")
        pyautogui.press("volumeup")

    # VOLUME DOWN
    elif "volume down" in command:
        print("Decreasing volume")
        pyautogui.press("volumedown")

    else:
        print("Command not recognized")