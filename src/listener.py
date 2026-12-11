import speech_recognition as sr

def listen():                              # our function

    recognizer = sr.Recognizer()           # recognize the audio, acts like brain 

    with sr.Microphone() as source:        # just listen the audio acts as ears
        print("Listening...")

        # recognizer.adjust_for_ambient_noise(source, duration=0.5)

        audio = recognizer.listen(source)  # here the .listen() is a method belonging to recognizer object 

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text.lower()

    except sr.UnknownValueError:
        print("Please repeat again")
        return ""

    except sr.RequestError:
        print("Speech recognition service is unavailable.")
        return ""







'''
1. sr.Recognizer() — Class or object?
Recognizer is a class provided by the speech_recognition library.
Here:
- sr → Library alias.
- Recognizer → Class.
- () → Calls the class constructor to create an object.
- recognizer → Variable holding that object.

So, technically:
sr.Recognizer is a class, and sr.Recognizer() creates an object of that class.


2. .listen(source) — Function or method?
It is a method.

Why?
Because listen() belongs to the Recognizer class and is called using its object, recognizer.
A method is a function associated with a class or object.


3. whats the difference between the method and function?
Function: A reusable block of code that performs a task. It can exist independently.
Method: A function that belongs to a class or object.


4. 
import speech_recognition as sr

recognizer = sr.Recognizer()

recognizer.listen(source)
recognizer.recognize_google(audio)
recognizer.adjust_for_ambient_noise(source)

Here's the relationship:
- sr → Module (SpeechRecognition)
- Recognizer → Class inside that module
- recognizer → Object created from that class
- listen(), recognize_google(), adjust_for_ambient_noise() → Methods available on that object.
One important distinction: They are not Python built-in methods. They are methods provided by the external SpeechRecognition library.

One important concept: Not everything inside a module is a class. A module can contain classes, functions, exceptions, and other objects.



'''

