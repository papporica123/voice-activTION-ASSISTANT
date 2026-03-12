import speeech_recognition as sr
import pyttx3
from datetime import datetime
def speak(text):
    engine=pyttx3.init()
    engine.setproperty("rate",150)
    engine.say(text)
    engine.runAndWait()
def get_audio():
    r=sr.recognizer
    with sr.Microphone() as source:
        print("????speak now")
        audio=r.listen(source)
        try:
            command=r.recognize_google(audio)
            print(f"you said:{command}")
            return command.lower()
        except sr.UnknownValueError:
            print("could not understand")
        except sr.RequestError as e:
            print(f"api error:{e}")
    return
def respond_to_command(command):
    if "hello" in command:
        speak("Hi there , how can i help you?")
    elif "your name" in command:
        speak("i am your python assistant")
    elif "time" in command:
        now=datetime.now().strftime("%H:%M")
        speak(f"the time is{now}")
    elif "exit" in command or "stop" or "bye" in command:
        speak("goodbye!")
        return False
    else: 
        speak("im not sure how to help with that")
    return True
def main():
    speak("Voice assistant activated.Say something!")
    while True:
        command=get_audio()
        if command and not respond_to_command(command):
            break
if__name__=="__main__":
    main()