# Password Strength Analyzer & Security Awareness Tool

A web application that analyses password strength, gives tailored security recommendations, and teaches good password habits.

## Features

- **Password strength analysis**: score out of 100 with a colour-coded meter
- **Complexity validation**: live checklist (length, upper/lower case, numbers, symbols)
- **Common password detection**: checks against a list of widely used passwords
- **Pattern detection**: repeated characters, keyboard walks (qwerty), years, and letter-for-symbol tricks such as P@ssw0rd
- **Crack-time estimate**: based on entropy and an assumed 10 billion guesses per second
- **Security recommendations**: advice built from whatever the password is missing
- **Security awareness page**: 10 practical tips
- **Awareness quiz**: 5 questions with explanations and a final score
- **PDF report**: downloadable summary (the password is never included)
- **Passphrase generator**: random 5-word passphrases using Python's secrets module

## Tech stack

Python 3, Flask, HTML/CSS/JavaScript, fpdf2, Git/GitHub

## Project structure

password-analyzer/
- app.py : Flask web server and routes
- analyzer.py : password analysis logic
- report.py : PDF report generation
- data/common_passwords.txt : list of common passwords
- data/wordlist.txt : words for the passphrase generator
- templates/index.html : analyzer page
- templates/awareness.html : security tips page
- templates/quiz.html : awareness quiz
- requirements.txt : Python libraries needed
- README.md : this file

## How to run

1. Install Python 3.11 or newer.
2. Download or clone this repository and open a terminal in its folder.
3. Create and activate a virtual environment:

       python -m venv venv
       venv\Scripts\activate

4. Install the requirements:

       python -m pip install -r requirements.txt

5. Start the app:

       python app.py

6. Open http://127.0.0.1:5000 in your browser.

## How the score works

1. Entropy = length x log2(size of the character pool). More bits means harder to guess.
2. The score starts from entropy (80 bits or more gives full marks).
3. Each weak pattern removes 20 points.
4. Passwords under 8 characters are capped at 20, common passwords at 5, and letter-swap tricks at 10.
5. Labels: Weak (under 30), Fair (30-54), Strong (55-79), Very Strong (80 and above).

## Privacy and security

- Passwords are analysed in memory and are never saved, logged, or written to the PDF report.
- Input is limited to 128 characters.
- The passphrase generator uses the secrets module (cryptographically secure), not random.

## Limitations and future work

- The common password list is small. Replace it with a large leaked-password list for better detection.
- The passphrase word list has about 300 words (about 48 bits for 5 words plus a number). A list of about 7,800 words would be stronger.
- Possible additions: breach check with the Have I Been Pwned range API, multi-language support, and an online deployed version.

## Author

Nanthitha A