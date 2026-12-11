import os
import webbrowser        # It is python's built-in webbrowser module that open URLs in the default browser.
from urllib.parse import quote_plus

def open_application(app_name):
    apps = {
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "chrome": "chrome.exe",
        # "vscode": "code"
    }
    if app_name in apps:
        os.startfile(apps[app_name])
        return True
    return False


def open_website(site_name):
    websites = {
        "youtube": "https://www.youtube.com",
        "google": "https://www.google.com",
        "instagram": "https://www.instagram.com",
        "github": "https://www.github.com",
        "chatgpt": "https://chatgpt.com"
    }
    if site_name in websites:
        webbrowser.open(websites[site_name])
        return True
    return False

def google_search(query):

    url = "https://www.google.com/search?q=" + quote_plus(query)
    webbrowser.open(url)


def youtube_search(query):

    url = "https://www.youtube.com/results?search_query=" + quote_plus(query)
    webbrowser.open(url)