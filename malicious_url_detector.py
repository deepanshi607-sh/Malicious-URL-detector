
import re
import socket

def check_url(url):

    # Add https if missing
    if not url.startswith("http"):
        url = "https://" + url

    # Check URL format
    pattern = r"^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"

    if not re.match(pattern, url):
        print("Invalid URL!")
        return

    # Check if website exists
    domain = url.split("//")[1].split("/")[0]

    try:
        socket.gethostbyname(domain)
    except:
        print("Website does not exist!")
        return

    # Check suspicious words
    words = ["login", "free", "verify", "password", "bank"]

    for word in words:
        if word in url.lower():
            print("Warning! Suspicious URL detected.")
            return

    print("URL looks safe!")

print("Malicious URL Detector")

url = input("Enter URL: ")

check_url(url)
