<p align="center">
  <img src="banner.png" alt="Demon AI Desktop Assistant Banner" width="100%">
</p>

# Demon — Personal AI Desktop Assistant

Demon is a Python-based, voice-controlled personal desktop assistant designed to perform PC automation, retrieve information from the internet, interact through AI-powered conversations, and maintain persistent user memory.

The assistant listens for a wake word, processes voice commands, performs requested tasks, and responds using text-to-speech.

## Features

### 1. Voice Interaction
- Speech recognition using Google Speech Recognition.
- Voice responses using pyttsx3.
- Wake-word activation.
- Continuous listening.
- Voice-controlled shutdown and deactivation.

### 2. PC Automation
- Open applications such as Notepad, Calculator, and Chrome.
- Open websites such as YouTube, Google, Instagram, GitHub, and ChatGPT.
- Search Google using voice commands.
- Search YouTube using voice commands.

### 3. Internet Integration
- Retrieve weather information for a specified city using Open-Meteo.
- Retrieve news headlines using NewsAPI.

### 4. AI-Powered Conversations
- AI responses using Google's Gemini API.
- Automatic fallback between configured AI models.
- Conversation history maintained during the current session.
- Reset conversation history using a voice command.
- Integration with persistent memory to provide personalized AI responses.

### 5. Persistent Memory
- Explicitly save information using voice commands.
- Retrieve previously saved information.
- Update existing memories.
- Forget specific saved information.
- List all stored memories.
- Store information locally using JSON.
- Retain saved information across application restarts.
- Allow Gemini to access saved memories when generating responses.
- Synchronize conversation history when memories are modified.

## Technologies Used

- **Python 3.13**
- SpeechRecognition
- PyAudio
- pyttsx3
- Requests
- Google Gen AI SDK
- Open-Meteo API
- NewsAPI
- JSON
- pathlib

## Project Structure

```text
Demon/
│
├── src/
│   ├── __init__.py
│   ├── ai_chat.py
│   ├── command_processor.py
│   ├── listener.py
│   ├── memory.py
│   ├── news.py
│   ├── pc_automation.py
│   ├── speech.py
│   └── weather.py
│
├── banner.png
├── LICENSE
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

**Note:** `memory.json` is generated automatically in the project root when information is first saved. It is excluded from version control because it may contain private user information.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/krishna21dabar/Demon.git
cd Demon
```

### 2. Create a Virtual Environment

```bash
py -3.13 -m venv virenv313
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\virenv313\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure API Keys

Demon requires API keys for Gemini AI and NewsAPI.

Set the following Windows environment variables using PowerShell:

```powershell
setx GEMINI_API_KEY "YOUR_GEMINI_API_KEY"
setx NEWS_API_KEY "YOUR_NEWS_API_KEY"
```

Replace the placeholders with your own API keys.

Restart your terminal or VS Code after setting the environment variables.

**Security:** Never upload API keys to GitHub or hardcode them in source files.

Weather information is retrieved through Open-Meteo and does not require an API key.

## Running Demon

After completing the setup, run:

```bash
python main.py
```

Demon will start listening for its wake word.

## Example Voice Commands

| Purpose | Voice Command |
|---|---|
| Activate | Hey Demon |
| Open an application | Open Notepad |
| Open a website | Open YouTube |
| Google search | Search Python tutorials |
| YouTube search | Search Java DSA on YouTube |
| Weather | Weather in Jaipur |
| News | Tell me the news |
| AI conversation | Ask any question |
| Reset AI conversation | Reset conversation |
| Remember information | Remember that my hobby is gaming |
| Retrieve information | What is my hobby? |
| Update information | Update my hobby to coding |
| Forget information | Forget my hobby |
| List all memories | What do you remember about me? |
| Deactivate assistant | Go to sleep |
| Exit program | Exit |

## Persistent Memory — How It Works

Demon uses a local JSON file (`memory.json`) to store information explicitly provided by the user.

Memory operations are implemented in `src/memory.py` and integrated with voice commands through `src/command_processor.py`.

Gemini accesses the saved information through `src/ai_chat.py` to generate responses using relevant personal context.

Saved memories remain available even after Demon is closed and restarted.

## Important Notes

- A working microphone and internet connection are required.
- Speech recognition uses Google's online recognition service.
- Gemini model availability and API quotas may affect AI responses.
- Conversation history is stored temporarily in RAM and is cleared when the program exits or is reset.
- Persistent memories are stored locally in `memory.json`.
- News availability depends on the NewsAPI plan and its limitations.
- API keys and personal memory data should never be committed to a public repository.

## Future Improvements

Potential future development includes:

- Improved error handling and application reliability.
- Expanded voice-command capabilities.
- Improved user experience and response handling.
- Additional testing and performance improvements.

---

**Demon — Your Personal AI Desktop Assistant.**