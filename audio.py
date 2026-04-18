import speech_recognition as sr
import pyttsx3

try:
    engine = pyttsx3.init()
except Exception as e:
    print(f"Warning: Could not initialize pyttsx3: {e}")
    engine = None

def speak(text):
    print(f"Assistant: {text}")
    if engine:
        engine.say(text)
        engine.runAndWait()

def listen():
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("Listening...")
            r.adjust_for_ambient_noise(source, duration=0.5)
            # Added timeout so it doesn't block forever waiting for speech
            audio = r.listen(source, timeout=5, phrase_time_limit=15)

        try:
            command = r.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            return ""
        except sr.WaitTimeoutError:
            return ""
        except sr.RequestError as e:
            print(f"Could not request results; {e}")
            return ""
    except Exception as e:
        print(f"Microphone error: {e}")
        return ""
