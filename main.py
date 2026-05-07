import datetime
import webbrowser
import time
from gtts import gTTS
import os
import speech_recognition as sr
from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_ai(question):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": question}
        ]
    )

    return response.choices[0].message.content

def speak(text):
    print("Speaking:", text)
    tts = gTTS(text=text, lang='en')
    tts.save("voice.mp3")
    os.system("afplay voice.mp3")
    os.remove("voice.mp3")

def take_command():
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.adjust_for_ambient_noise(source)

        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
        except:
            return ""

    try:
        command = r.recognize_google(audio, language='en-IN')
        print("you said:", command)
        return command.lower()
    except:
        print("sorry, didn't catch that")
        return ""

print("Jarvis starting...")
speak("Jarvis starting...")

name = input("what is your name?")

if name.lower() == 'prithwi':
    print("welcome sir Prithwi")
    speak("welcome sir Prithwi")
else:
    print(f"Hello", name)
    speak(f"Hello" + name)

print("Jarvis is ready")
speak("Jarvis is ready")

while True:
    command = take_command()

    if command == "":
        continue

    if "hello" in command:
        print("Hello boss")
        speak("Hello boss")

    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M:%S")
        print("current time is:", time)
        speak("current time is " + time)

    elif "date" in command:
        today = datetime.date.today()
        speak(f"today's date is {today}")

    elif "who are you" in command:
        speak("I am your personal assistant Jarvis,created by your boss")

    elif "google" in command:
        print("opening Google...")
        speak("opening Google...")
        webbrowser.open("https://www.google.com")

    elif "search" in command:
        query = command.replace("search", "").strip()
        print("searching for", query)
        speak("searching for" + query)
        webbrowser.open("https://www.google.com/search?q={query}")

    elif "youtube" in command:
        print("opening youtube")
        speak("opening youtube")
        webbrowser.open("https://www.youtube.com")

    elif "play" in command:
        query = command.replace("play", "")
        speak(f"playing {query}")
        webbrowser.open(f"https://www.youtube.com/results?search_query={query}")

    elif "notes" in command:
        print("opening notes")
        speak("opening notes")
        os.system("open -a Notes")

    elif "exit" in command:
        print("Good Bye boss")
        speak("Good Bye boss")
        break

    elif any(word in command for word in ["search", "google", "find"]):
        speak("Searching on Google")
        webbrowser.open(f"https://wwww.google.com/search?q={command}")

    else:
        print("Sending to AI...")
        answer = ask_ai(command)
        print("AI:", answer)
        speak(answer)









