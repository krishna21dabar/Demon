import json                  # Python's built-in module for working with JSON.
from pathlib import Path     # pathlib = Python's module for handling file and folder paths, Path = Class that creates path objects.

# MEMORY_FILE - location or path of memory.json
MEMORY_FILE = Path(__file__).resolve().parent.parent / "memory.json"  


'''
__file__ is a special Python variable that gives the path of the current Python file.
Path(__file__) - Converts that path string into a Path object.
.resolve() - Gives the absolute, resolved path of the current file.
.parent gives the containing directory.
/ "memory.json" - The / operator joins two path components.

Why use this instead of writing the path directly?
We could simply write:
MEMORY_FILE = Path("E:/Demon/memory.json")
But this hardcodes the location.
Using:
MEMORY_FILE = Path(__file__).resolve().parent.parent / "memory.json"
makes the path relative to the location of memory.py.
So even if you move the entire Demon project to another drive or folder, the code can still locate the correct memory.json, provided the project structure remains the same.
Important: This line only creates a path object. It does NOT create the actual memory.json file. You must create or write the file separately.
'''


# Reads JSON file and converts it into Python data.
def load_memory():
    if not MEMORY_FILE.exists():
        return {}
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:      # encoding="utf-8" - Supports different languages and characters.
            memory = json.load(file)           # json.load(file) — Reads JSON and converts it into Python data.
        if not isinstance(memory, dict):       # Checks whether the loaded data is a dictionary
            raise ValueError("Memory file must contain a dictionary.")
        return memory
    
    except json.JSONDecodeError as error:
        raise ValueError("Memory file contains invalid JSON.") from error


# Write Python data into JSON file     
def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memory, file, indent=4, ensure_ascii=False)     # json.dump() - Converts Python data into JSON and writes it


 # remember() — Save a new fact
def remember(key, value):                   
    memory = load_memory()
    memory[key] = value
    save_memory(memory)
    return True


# retrieve() — Find a previously saved fact
def retrieve(key):                          
    memory = load_memory()
    return memory.get(key)


# update_memory() — Modify an existing fact
def update_memory(key, new_value):          
    memory = load_memory()
    if key not in memory:
        return False
    memory[key] = new_value
    save_memory(memory)
    return True


# forget() — Delete a saved fact.
def forget(key):
    memory = load_memory()
    if key not in memory:
        return False
    del memory[key]
    save_memory(memory)
    return True


# list_memory() - display everything stored in its memory
def list_memory():
    memory = load_memory()
    if not memory:           # not memory checks whether the Python object is falsy, not whether the JSON file itself is empty.
        return {}
    return memory












'''
from pathlib import Path

MEMORY_FILE = Path(__file__).resolve().parent.parent / "memory.json"

print("Current file:", __file__)
print(type(__file__))
print()
print("Current file Path object:", Path(__file__))
print(type(Path(__file__)))
print()
print("Absolute path of current file:", Path(__file__).resolve())
print()
print("Current directory(folder):", Path(__file__).resolve().parent)
print()
print("Project directory:", Path(__file__).resolve().parent.parent)
print()
print("Memory file:", MEMORY_FILE)
'''

'''
encoding="utf-8"
Allows Demon to save text containing different languages and special characters.

ensure_ascii=False
By default, JSON converts non-ASCII characters into Unicode escape sequences.

For example:
memory = {"greeting": "नमस्ते"}

With ensure_ascii=True (default), the JSON file stores:
{"greeting": "\u0928\u092e\u0938\u094d\u0924\u0947"}

With ensure_ascii=False, it stores:
{"greeting": "नमस्ते"}

Both represent the same text, but the second is easier to read.
'''