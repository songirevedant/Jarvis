import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary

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
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linked.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link)
    else:
        speak("I am sorry, I cant complete your request.")

if __name__ == "__main__":
    speak("Jarvis initialized......")
    while True:

        # wake word jarvis
        r = sr.Recognizer()
        print("Recognizing")
        try:
            with sr.Microphone() as source:
                print("Jarvis is activated")
                audio = r.listen(source, timeout=1, phrase_time_limit=2)
            word = r.recognize_google(audio)
            if(word.lower() == "jarvis"):
                speak("Hello Sir")
                print("Hello Sir")

                # listen the command
                with sr.Microphone() as source:
                    print("Listening")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    print(command)

                    processCommand(command)
        except Exception as e:
            print("Jarvis Deactivated".format(e))
            speak("Jarvis Deactivated")
            break
            


