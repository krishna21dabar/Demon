import pyttsx3
import re            # re(Regular Expressions) is a built-in Python module, it helps to search, match, extract, replace, or remove patterns in strings.

def clean_text(text):
    text = re.sub(r'[*#_`>]', '', text)  # re.sub(pattern, replacement, string) i.e. r'[*]' → Find asterisks (*) and '' → Replace them with nothing and text → The original string
    return text

def speak(text):
    engine = pyttsx3.init()

    engine.setProperty("rate", 210)
    engine.setProperty("volume", 1.0)

    engine.say(text)
    engine.runAndWait()
    engine.stop()

# speak("HII i am jarvis. How can i help you")
# speak("HII i am jarvis. How can i help you")
# speak("HII i am jarvis. How can i help you")

