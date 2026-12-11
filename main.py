from src.listener import listen
from src.speech import speak
from src.command_processor import process_command, respond

EXIT_COMMANDS = ["exit", "quit", "goodbye"]
SLEEP_COMMANDS = ["deactivate", "go to sleep", "that's all", "stop"]
WAKE_WORDS = ["hey demon", "hello demon", "wake up demon", "bahan chod", "wake up", "demon"]

respond("Hii I am Demon, your personal assistant. Say my wake word whenever you need my assistance.")

def activated():
    respond("Demon is up... Tell me, whats the matter?")
    while True:
        command = listen()
        if not command:
            continue
        if command in EXIT_COMMANDS:
            respond("Shutting down the program")
            return False
        if command in SLEEP_COMMANDS:
            respond("Demon signing off. Peace out")
            return True
        process_command(command)

def wakeupword(command):
    if command in WAKE_WORDS:
        return activated()
    return True


while True:
    command = listen()
    if not command:
        continue    #continue immediately stops the current iteration of a loop and jumps back to the beginning of that loop for the next iteration.
    if command in EXIT_COMMANDS:
        respond("Shutting down the program")
        break
    if wakeupword(command) is False:
        break
