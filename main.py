from src.listener import listen
from src.speech import speak
from src.command_processor import process_command, respond

respond("Hii I am Demon, your personal assistant. Say my wake word whenever you need my assistance.")

def activated():
    respond("Demon is up... Tell me, whats the matter?")
    while True:
        command = listen()
        if not command:
            continue
        if command in ["exit", "quit", "goodbye", "deactivate", "go to sleep", "that's all", "stop"]:
            respond("Demon signing off. Peace out")
            return
        process_command(command)

def wakeupword(command):
    if command in ["hey demon", "hello demon", "wake up demon", "bahan chod", "wake up", "demon"]:
        activated()


while True:
    command = listen()
    if not command:
        continue    #continue immediately stops the current iteration of a loop and jumps back to the beginning of that loop for the next iteration.
    if command in ["exit", "quit", "goodbye", "deactivate", "go to sleep", "that's all", "stop"]:
        respond("Shutting down the program")
        break
    else:
        wakeupword(command)

