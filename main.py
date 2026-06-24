import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary

#pip install pocketsphinx 


recognizer = sr.Recognizer()
engine = pyttsx3.init()


def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open instagram" in c.lower():
        webbrowser.open("https://instagram.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    pass


if __name__ == "__main__":
    speak("Initializing Jarvis .....")


    while True:
        #Listen for the wake word "Jarvis"
        # get audio from microphone
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("Listnening....")
            audio = r.listen(source, phrase_time_limit=1)


        print("recognizing...")

        #recognize speech using google recognizer
        try:
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("Ya")

                #Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)


                    processCommand(command)


        except Exception as e:
            print("Error;{0}".format(e))
