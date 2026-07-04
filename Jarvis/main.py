from weather import execute_weather_command
from clipboard import execute_clipboard_command
from system import execute_system_command
from commands import execute_command
from speech import speak
from listen import listen
from ai import ask_ai
from memory import remember, recall

running = False


def start_jarvis():
    global running

    if running:
        return

    running = True

    print("Starting JARVIS...")

    speak("Hello Sir. I am Jarvis. Standing by.")

    while running:

        command = listen()

        if not command:
            continue

        command = command.lower().strip()

        # ---------------- QUIT ----------------

        if (
            "quit" in command
            or "exit" in command
            or "shutdown" in command
        ):
            speak("Thank you, Sir. Shutting down.")
            running = False
            break

        # ---------------- MEMORY (SAVE) ----------------

        if command.startswith("remember "):
            try:
                text = command.replace("remember ", "", 1)

                key, value = text.split(" is ", 1)

                key = key.replace("my ", "").strip().lower()

                remember(key, value.strip().lower())

                speak("I will remember that, Sir.")

            except Exception:
                speak("Please say it like, Remember my name is Lava.")

            continue

        # ---------------- MEMORY (RECALL) ----------------

        if command.startswith("what is my "):

            key = command.replace("what is my ", "").strip().lower()

            value = recall(key)

            if value:
                speak(f"Your {key} is {value}, Sir.")
            else:
                speak("I don't remember that yet, Sir.")

            continue

        # ---------------- CLIPBOARD ----------------

        result = execute_clipboard_command(command)

        if result:
            print(result)
            speak(result)
            continue

        # ---------------- WEATHER ----------------

        result = execute_weather_command(command)

        if result:
            print(result)
            speak(result)
            continue

        # ---------------- SYSTEM ----------------

        result = execute_system_command(command)

        if result:
            print(result)
            speak(result)
            continue

        # ---------------- COMMANDS ----------------

        result = execute_command(command)

        if result:
            print(result)
            speak(result)
            continue

        # ---------------- AI ----------------

        print("Calling AI...")

        answer = ask_ai(command)

        print("AI Returned:")
        print(answer)

        speak(answer)


def stop_jarvis():
    global running
    running = False


if __name__ == "__main__":
    start_jarvis()