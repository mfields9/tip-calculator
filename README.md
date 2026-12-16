# Tip Calculator
Live site: https://tip-calculator-faeu.onrender.com/

## What it does
Allows you to calculate a tip at a restaurant, based on the bill amount, tip percentage, and number of people splitting the bill. 

## How I used AI
Using ChatGPT I uploaded this prompt: ```csharp
I am a beginner learning Python and Flask. Build a small Flask app:
a calculator that calculates the tip of a bill at a restauratn. Which also has the capabilities to be split amongst up to 4 people.

Requirements:
- app.py with app = Flask(__name__) and one route per page
- templates/base.html with a main navigation bar linking every page
  and a footer; every other page extends it with {% block content %}
- at least 3 HTML pages: index.html plus at least two more
- at least one HTML form that the app processes and responds to
- Bootstrap 5 from a CDN for styling, no other frameworks
- no database: keep data in a Python list or read it from a JSON file
- requirements.txt containing Flask and gunicorn
- end app.py with: if __name__ == "__main__": app.run(debug=True)

Show every file with its full path, and explain each file in one
or two sentences.

## How to run it
pip install -r requirements.txt
python app.py
