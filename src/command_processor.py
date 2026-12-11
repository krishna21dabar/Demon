from src.speech import speak
from src.pc_automation import open_application, open_website, google_search, youtube_search
from src.weather import get_weather
from src.news import get_news
from src.ai_chat import ask_gemini, reset_conversation
from src.memory import (remember, retrieve, update_memory, forget, list_memory)

def process_command(command):
    command = command.lower().strip()

    if not command:
        return

    
    elif "your name" in command:
        respond("My name is Demon.")

    elif "how are you" in command:
        respond("I am doing great. How can I help you?")

    elif "hello" in command:
        respond("Hello! Nice to hear from you.")


    elif command.startswith("open "):
        openfunc(command)

    elif command.startswith("search ") and " on youtube" in command:
        search_on_yt(command)

    elif command.startswith("search "):
        search_on_google(command)


    elif "weather in" in command:
        city = command.split("weather in", 1)[1].strip()     # Splits the command at "weather in" once, takes the part after it using [1], and strip() removes extra whitespace to extract the city name.
        weather = get_weather(city)

        if weather:
            temperature = weather["temperature"]
            humidity = weather["humidity"]
            feels_like = weather["feels_like"]
            wind_speed = weather["wind_speed"]

            response = (
                f"The temperature in {city} is {temperature} degrees Celsius. "
                f"It feels like {feels_like} degrees. "
                f"Humidity is {humidity} percent, "
                f"and wind speed is {wind_speed} kilometers per hour."
            )
            respond(response)
        else:
            respond("Sorry, I couldn't find weather information for that city.")


    elif "news" in command:

        respond("Here are the latest headlines.")

        articles = get_news()

        if articles:
            for article in articles:
                respond(article["title"])
        else:
            respond("Sorry, I couldn't fetch the news right now.")

    elif "reset conversation" in command:
        reset_conversation()
        respond("Conversation history cleared. Let's start fresh.")

    elif command.startswith("remember that "):
        remember_command(command)    

    elif command.startswith("what is my ") or command.startswith("what's my "):
        retrieve_command(command)

    elif command.startswith("update my "):
        update_memory_command(command)

    elif command.startswith("forget my "):
        forget_command(command)

    elif "what do you remember about me" in command:
        list_memory_command()

    else:
        response = ask_gemini(command)
        respond(response)
    # else:
    #     respond("Sorry, I don't know that command yet.")






def respond(message):
    print(message)
    speak(message)


def openfunc(command):
    name = command.replace("open ", "").strip()       # removes "open" from command string
 
    if not name:                                     # handles if no app name is spoken, for example user says only "open" then name becomes ""
        respond("Please specify, What to open.")
        return
    
    if open_application(name):
        speak(f"Opening {name}")

    elif open_website(name):
        speak(f"Opening {name}")

    else:
        respond("Sorry, I don't know this application or website yet.")   # handles if user say "open xyz"


def search_on_yt(command):
        query = command.replace("search ", "", 1)        # 1 → Replace only the first occurrence.
        query = query.replace(" on youtube", "", 1).strip() # .strip() → Remove leading/trailing whitespace
        youtube_search(query)
        respond(f"Searching {query} on YouTube")


def search_on_google(command):
        query = command.replace("search ", "", 1).strip()
        google_search(query)
        respond(f"Searching {query} on Google")


def remember_command(command):
    fact = command.replace("remember that ", "", 1).strip()

    if " is " not in fact:
        respond("Please tell me what you want me to remember.")
        return
    
    key, value = fact.split(" is ", 1)

    key = key.strip()
    if key.startswith("my "):
        key = key.replace("my ", "", 1)
    value = value.strip()

    if not key or not value:
        respond("Please provide both the information and its value.")
        return

    remember(key, value)
    reset_conversation()             # so that ai model memory and json memory stay consistant

    respond(f"Okay, I'll remember that your {key} is {value}.")


def retrieve_command(command):
    key = command.replace("what is my ", "", 1).strip()
    key = key.replace("what's my ", "", 1).strip()

    value = retrieve(key)

    if value is None:
        respond(f"Sorry, I don't remember your {key}.")
        return

    respond(f"Your {key} is {value}.")


def update_memory_command(command):
    fact = command.replace("update my ", "", 1).strip()

    if " to " not in fact:
        respond("Please tell me what you want to update and its new value.")
        return

    key, new_value = fact.split(" to ", 1)

    key = key.strip()
    if key.startswith("my "):
        key = key.replace("my ", "", 1)
    new_value = new_value.strip()

    if not key or not new_value:
        respond("Please provide both the memory and its new value.")
        return

    if update_memory(key, new_value):
        reset_conversation()
        respond(f"Okay, I've updated your {key} to {new_value}.")
    else:
        respond(f"I couldn't find your {key} in my memory.")


def forget_command(command):
    key = command.replace("forget my ", "", 1).strip()

    if forget(key):
        reset_conversation()
        respond(f"Okay, I've forgotten your {key}.")
    else:
        respond(f"I couldn't find your {key} in my memory.")


def list_memory_command():
    memory = list_memory()

    if not memory:
        respond("I don't have anything saved in my memory yet.")
        return

    respond("Here is what I remember about you.")

    for key, value in memory.items():
        response = f"Your {key} is {value}."
        respond(response)


