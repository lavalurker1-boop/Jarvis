import speech_recognition as sr

recognizer = sr.Recognizer()

recognizer.pause_threshold = 1.0
recognizer.non_speaking_duration = 0.5
recognizer.dynamic_energy_threshold = True

mic = sr.Microphone()

with mic as source:
    print("Calibrating microphone...")
    recognizer.adjust_for_ambient_noise(source, duration=1)

print("🎤 Listening...")


def listen():
    with mic as source:

        try:
            audio = recognizer.listen(
                source,
                timeout=None,
                phrase_time_limit=8
            )

            print("Recognizing...")

            text = recognizer.recognize_google(audio)

            print("You said:", text)

            return text.lower()

        except sr.UnknownValueError:
            return None

        except sr.RequestError:
            print("Speech service unavailable.")
            return None