import datetime
import speech_recognition as sr
import pyttsx3

# Text-to-Speech Engine Initialize karna
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Male voice (JARVIS)
engine.setProperty('rate', 170)             # Speech Speed

def speak(text):
    """JARVIS ki awaaz mein bolne ka function."""
    print(f"\n[JARVIS]: {text}")
    engine.say(text)
    engine.runAndWait()

def wish_user():
    """Waqt ke hisab se greet karne ka function."""
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning, Sir.")
    elif 12 <= hour < 18:
        speak("Good Afternoon, Sir.")
    else:
        speak("Good Evening, Sir.")
    speak("Zill AI Assistant is online. How may I help you today?")

def listen():
    """Mic se awaaz sun ke text mein convert karne ka function."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        recognizer.pause_threshold = 1
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source)

    try:
        print("🧠 Recognizing speech...")
        query = recognizer.recognize_google(audio, language='en-US')
        print(f"[You]: {query}")
        return query.lower()
    except sr.UnknownValueError:
        speak("My apologies, Sir. I didn't catch that. Could you repeat?")
        return ""
    except sr.RequestError:
        speak("Network error encountered. Please check your connection.")
        return ""

def generate_ai_response(prompt):
    """Query ka jawab dene ka logic."""
    if "time" in prompt:
        return f"The current time is {datetime.datetime.now().strftime('%I:%M %p')}."
    elif "your name" in prompt or "who are you" in prompt:
        return "I am Zill AI Assistant, your personal voice assistant."
    elif "who created you" in prompt or "who made you" in prompt:
        return "I was created as part of the Generative AI PBL project at Superior University."
    else:
        return f"Processing your query: '{prompt}'. System is fully operational!"

def main():
    wish_user()
    while True:
        query = listen()
        if not query:
            continue

        if "exit" in query or "quit" in query or "bye" in query or "stop" in query:
            speak("Shutting down core systems. Goodbye, Sir!")
            break

        response = generate_ai_response(query)
        speak(response)

if __name__ == "__main__":
    main()