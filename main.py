import speech_recognition as sr
import webbrowser
import pyttsx3




recognizer = sr.Recognizer()
engine = pyttsx3.init()


def speak(text):
    engine.say(text)



if __name__ == "__main__":
    