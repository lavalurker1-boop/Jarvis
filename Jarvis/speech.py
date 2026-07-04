import asyncio
import edge_tts
import pygame
import os

VOICE = "en-US-EricNeural"

async def _speak(text):
    filename = "jarvis_voice.mp3"

    communicate = edge_tts.Communicate(
    text,
    VOICE,
    rate="+10%"
)
    await communicate.save(filename)

    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        await asyncio.sleep(0.1)

    pygame.mixer.music.unload()
    os.remove(filename)

def speak(text):
    print("JARVIS:", text)
    asyncio.run(_speak(str(text)))