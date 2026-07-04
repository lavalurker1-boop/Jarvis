import os
import subprocess
from pathlib import Path
from PIL import ImageGrab
import ctypes

from ctypes import POINTER, cast
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume


def get_volume():
    devices = AudioUtilities.GetSpeakers()

    interface = devices.Activate(
        IAudioEndpointVolume._iid_,
        CLSCTX_ALL,
        None
    )

    volume = cast(interface, POINTER(IAudioEndpointVolume))

    return volume


def execute_system_command(command):
    command = command.lower().strip()

    # ---------- Screenshot ----------
    if "screenshot" in command:

        screenshot_folder = Path("Screenshots")
        screenshot_folder.mkdir(exist_ok=True)

        count = len(list(screenshot_folder.glob("screenshot*.png"))) + 1

        filename = screenshot_folder / f"screenshot{count}.png"

        image = ImageGrab.grab()
        image.save(filename)

        return f"Screenshot saved as {filename.name}, Sir."

    # ---------- Create Folder ----------
    elif "create folder" in command:

        try:
            folder_name = command.split("create folder", 1)[1].strip()

            if folder_name.startswith("called "):
                folder_name = folder_name.replace("called ", "", 1)

            os.makedirs(folder_name, exist_ok=True)

            return f"Folder {folder_name} created successfully, Sir."

        except Exception:
            return "Please tell me the folder name."

    # ---------- Create File ----------
    elif "create file" in command:

        try:
            file_name = command.split("create file", 1)[1].strip()

            if file_name.startswith("called "):
                file_name = file_name.replace("called ", "", 1)

            if not file_name.endswith(".txt"):
                file_name += ".txt"

            with open(file_name, "w") as file:
                file.write("")

            return f"File {file_name} created successfully, Sir."

        except Exception:
            return "Please tell me the file name."

    # ---------- Lock Computer ----------
    elif "lock computer" in command or "lock pc" in command:

        ctypes.windll.user32.LockWorkStation()

        return "Locking your computer, Sir."

    # ---------- Volume Up ----------
    elif "volume up" in command or "increase volume" in command:

        volume = get_volume()

        current = volume.GetMasterVolumeLevelScalar()

        volume.SetMasterVolumeLevelScalar(
            min(current + 0.1, 1.0),
            None
        )

        return "Increasing volume, Sir."

    # ---------- Volume Down ----------
    elif "volume down" in command or "decrease volume" in command:

        volume = get_volume()

        current = volume.GetMasterVolumeLevelScalar()

        volume.SetMasterVolumeLevelScalar(
            max(current - 0.1, 0.0),
            None
        )

        return "Decreasing volume, Sir."

    # ---------- Mute ----------
    elif command == "mute" or "mute volume" in command:

        volume = get_volume()

        volume.SetMute(1, None)

        return "Muted, Sir."

    # ---------- Unmute ----------
    elif "unmute" in command:

        volume = get_volume()

        volume.SetMute(0, None)

        return "Volume restored, Sir."

    return None