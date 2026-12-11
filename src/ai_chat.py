import os
from google import genai
from src.memory import list_memory


MODELS = [
    # "gemini-4-hydrogen",
    "gemini-3.8-flash",
    "gemini-3.6-flash",
    "gemini-3.5-flash-lite",
    "gemma-4-31b-it"
]

# Stores conversation history in RAM
conversation_history = []

# Keep the latest 10 exchanges (20 messages)
MAX_HISTORY = 20


def ask_gemini(prompt):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return "Gemini API key not found."

    saved_memory = list_memory()
    memory_context = ""
    if saved_memory:
        memory_context = (
            "Here is what you know about the user from saved memory:\n"
            f"{saved_memory}\n"
            "Use this information when relevant. "
            "Do not invent personal facts that are not provided."
        )

    # Add the new question to a temporary history
    current_history = conversation_history + [
        {
            "role": "user",
            "parts": [{
                "text": f"{memory_context}\n\nUser's message: {prompt}"
            }]
        }
    ]

    try:
        with genai.Client(api_key=api_key) as client:

            for model in MODELS:

                try:
                    print(f"Trying model: {model}")

                    response = client.models.generate_content(      # model and contents are the two main required arguments in Gemini SDK usage
                        model=model,
                        contents=current_history
                    )

                    if response.text:                                 # response.text – accesses the generated text. and .text is a property (attribute)

                        # Save the successful conversation
                        conversation_history.extend([
                            {
                                "role": "user",
                                "parts": [{"text": prompt}]
                            },
                            {
                                "role": "model",
                                "parts": [{"text": response.text}]
                            }
                        ])

                        # Retain only the latest 10 exchanges
                        if len(conversation_history) > MAX_HISTORY:
                            del conversation_history[:-MAX_HISTORY]

                        print(f"Successful model: {model}")

                        return response.text

                    print(f"No response from {model}")

                except Exception as error:

                    status_code = getattr(error, "code", None)    # Safely retrieves the error's status code; returns None if the error object doesn't have a "code" attribute.

                    print(f"{model} failed: {error}")

                    if status_code in (404, 429, 500, 502, 503, 504):
                        print("Switching to next model...")
                        continue

                    return "Sorry, an API error occurred."

    except Exception as error:
        print("Client error:", error)

    return "Sorry, all available AI models are currently unavailable."


def reset_conversation():
    conversation_history.clear()





## WITHOUT CONVERSATION HISTORY
# import os
# from google import genai

# # Model priority: strongest first, higher quota models later
# MODELS = [
#     # "gemini-4-hydrogen",  
#     "gemini-3.8-flash",
#     "gemini-3.6-flash",
#     "gemini-3.5-flash-lite",
#     "gemma-4-31b-it"
# ]

# def ask_gemini(prompt):
#     api_key = os.getenv("GEMINI_API_KEY")

#     if not api_key:
#         return "Gemini API key not found."

#     try:
#         with genai.Client(api_key=api_key) as client:

#             for model in MODELS:

#                 try:
#                     print(f"Trying model: {model}")

#                     response = client.models.generate_content(
#                         model=model,
#                         contents=prompt
#                     )

#                     if response.text:
#                         print(f"Successful model: {model}")
#                         return response.text

#                     print(f"No response from {model}")

#                 except Exception as error:

#                     status_code = getattr(error, "code", None)

#                     print(f"{model} failed: {error}")

#                     # Try the next model for quota,
#                     # temporary server errors or unavailable models.
#                     if status_code in (404, 429, 500, 502, 503, 504):
#                         print("Switching to next model...")
#                         continue

#                     # Stop for authentication or other errors.
#                     return "Sorry, an API error occurred."

#     except Exception as error:
#         print("Client error:", error)

#     return "Sorry, all available AI models are currently unavailable."








# # ONLY ONE MODEL - RUN THREE TIMES 
# import os
# import time
# from google import genai


# def ask_gemini(prompt):

#     api_key = os.getenv("GEMINI_API_KEY")

#     if not api_key:
#         return "Gemini API key not found."

#     client = genai.Client(api_key=api_key)

#     for attempt in range(3):
#         try:
#             response = client.models.generate_content(  # model and contents are the two main required arguments in Gemini SDK usage
#                 model="gemini-3.8-flash",               
#                 contents=prompt
#             )

#             return response.text             # response.text – accesses the generated text. and .text is a property (attribute)

#         except Exception as error:
#             print("Gemini API Error:", error)

#             if attempt < 2:
#                 time.sleep(2 ** (attempt + 1))   # If the API request fails, wait 2 seconds before the first retry and 4 seconds before the second retry (exponential backoff); if all 3 attempts fail, return an error message.
#             else:
#                 return "Sorry, I am unable to generate a response right now."












