import pyperclip


def execute_clipboard_command(command):
    command = command.lower().strip()

    # ---------- Copy ----------
    if command.startswith("copy "):

        text = command.replace("copy ", "", 1)

        pyperclip.copy(text)

        return "Copied."

    # ---------- Show Clipboard ----------
    elif (
        command == "show clipboard"
        or command == "what is in my clipboard"
    ):

        text = pyperclip.paste()

        if text:
            return f"Clipboard contains: {text}"

        return "Your clipboard is empty."

    # ---------- Clear Clipboard ----------
    elif (
        command == "clear clipboard"
        or command == "empty clipboard"
    ):

        pyperclip.copy("")

        return "Clipboard cleared."

    # ---------- Paste ----------
    elif command == "paste":

        text = pyperclip.paste()

        if text:
            return text

        return "Your clipboard is empty."

    return None