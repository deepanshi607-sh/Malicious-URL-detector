# Malicious URL Detector

## Description
Malicious URL Detector is a Python-based cybersecurity project that checks website URLs for suspicious activities. It validates URL format, checks domain availability, and detects suspicious words to identify potentially unsafe links.

## Features
- Checks URL format.
- Adds HTTPS if missing.
- Checks whether the domain exists.
- Detects suspicious words like login, free, verify, password, and bank.
- Displays warning messages for suspicious URLs.

## Technologies Used
- Python
- Regular Expression (re) 
- Socket Module

## Requirements
- Python 3.x
- Internet connection for domain checking.

## How to Run

1. Download or clone this repository.
2. Open the project folder.
3. Run the following command:

```bash
python malicious_url_detector.py
```

4. Enter a URL when asked.
5. The program will display the result.


## Purpose
The main purpose of this project is to help users identify suspicious website links and improve awareness about online security.

## Disclaimer
This is a basic educational project. It checks common warning signs but cannot guarantee whether a website is safe or malicious.
