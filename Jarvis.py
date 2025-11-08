import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os

# Initialize text-to-speech engine
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # 0 for male, 1 for female

def speak(text):
    """Text को speech में convert करता है"""
    engine.say(text)
    engine.runAndWait()

def listen():
    """Speech को text में convert करता है"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("सुन रहा हूँ...")
        audio = r.listen(source)
        
        try:
            query = r.recognize_google(audio, language='hi-IN')
            print(f"आपने कहा: {query}")
            return query.lower()
        except Exception as e:
            return "sorry"

def wish_me():
    """समय के according greeting"""
    hour = datetime.datetime.now().hour
    if 0 <= hour < 12:
        speak("गुड मॉर्निंग सर!")
    elif 12 <= hour < 18:
        speak("गुड आफ्टरनून सर!")
    else:
        speak("गुड इवनिंग सर!")
    
    speak("मैं जार्विस आपकी क्या मदद कर सकता हूँ?")

def process_command(command):
    """User के commands process करता है"""
    if 'time' in command or 'समय' in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"सर अभी समय है {current_time}")
    
    elif 'date' in command or 'तारीख' in command:
        current_date = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"आज की तारीख है {current_date}")
    
    elif 'youtube' in command:
        speak("YouTube खोल रहा हूँ")
        webbrowser.open("https://youtube.com")
    
    elif 'google' in command:
        speak("Google खोल रहा हूँ")
        webbrowser.open("https://google.com")
    
    elif 'exit' in command or 'बंद करो' in command:
        speak("अलविदा सर! मिलते हैं फिर")
        return True
    
    else:
        speak("मैं इस कमांड को समझ नहीं पाया")
    
    return False

# Main function
if __name__ == "__main__":
    wish_me()
    
    while True:
        command = listen()
        if command == "sorry":
            continue
        
        if process_command(command):
            break
