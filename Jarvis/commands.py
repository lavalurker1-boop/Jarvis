import subprocess
import webbrowser
import os
from datetime import datetime


def execute_command(command):
    command = command.lower().strip()

    print(f"Command received: {command}")

    try:
        # ---------- Applications ----------

        if "open notepad" in command:
            subprocess.Popen(["notepad.exe"])
            return "Opening Notepad, Sir."

        elif "open calculator" in command:
            subprocess.Popen(["calc.exe"])
            return "Opening Calculator, Sir."

        elif "open chrome" in command:
            subprocess.Popen(
                r"C:\Program Files\Google\Chrome\Application\chrome.exe"
            )
            return "Opening Chrome, Sir."

        elif "open paint" in command:
            subprocess.Popen(["mspaint.exe"])
            return "Opening Paint, Sir."

        elif "open command prompt" in command or "open cmd" in command:
            subprocess.Popen(["cmd.exe"])
            return "Opening Command Prompt, Sir."

        elif "open file explorer" in command:
            subprocess.Popen(["explorer.exe"])
            return "Opening File Explorer, Sir."

        # ---------- Folders ----------

        elif "open downloads" in command:
            os.startfile(os.path.join(os.path.expanduser("~"), "Downloads"))
            return "Opening Downloads, Sir."

        elif "open documents" in command:
            os.startfile(os.path.join(os.path.expanduser("~"), "Documents"))
            return "Opening Documents, Sir."

        elif "open desktop" in command:
            os.startfile(os.path.join(os.path.expanduser("~"), "Desktop"))
            return "Opening Desktop, Sir."

        # ---------- Websites ----------

        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            return "Opening YouTube, Sir."

        elif "open google" in command:
            webbrowser.open("https://www.google.com")
            return "Opening Google, Sir."

        elif "open github" in command:
            webbrowser.open("https://github.com")
            return "Opening GitHub, Sir."

        # ---------- Search ----------

        elif command.startswith("search google for "):
            query = command.replace("search google for ", "")
            webbrowser.open(
                f"https://www.google.com/search?q={query}"
            )
            return f"Searching Google for {query}, Sir."

        elif command.startswith("search youtube for "):
            query = command.replace("search youtube for ", "")
            webbrowser.open(
                f"https://www.youtube.com/results?search_query={query}"
            )
            return f"Searching YouTube for {query}, Sir."

        # ---------- Time ----------

        elif "what time is it" in command or "tell me the time" in command:
            current = datetime.now().strftime("%I:%M %p")
            return f"The time is {current}, Sir."

        # ---------- Date ----------

        elif "what is today's date" in command or "what is the date" in command:
            today = datetime.now().strftime("%d %B %Y")
            return f"Today is {today}, Sir."

        return None

    except Exception as e:
        print(e)
        return "Sorry Sir, I couldn't complete that command."