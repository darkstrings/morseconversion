Morse Code Converter

A clean, responsive Flask web application for converting between English text and Morse code. Built with WTForms, Bootstrap 5, and a polished UI featuring a themed background image and accessible form design.

🚀 Features

- Convert Text → Morse

- Convert Morse → Text
 
- Strict validation for Morse input (dots, dashes, spaces only)
  
- Canonical spacing rules (1 space between letters, 3 spaces between words)

- Responsive Bootstrap 5 layout
  
- Background image with dark overlay for readability

- Monospace output for clarity

- Error messages that don’t shift or resize the layout

- Clean, modern UI with consistent spacing and typography

🖼️ Screenshot
![Morse Code Converter Screenshot](./static/screenshot.png)


🧠 How It Works

- Text → Morse

- Normalizes input

- Converts A–Z, 0–9, and common punctuation

- Preserves word boundaries

- Outputs canonical Morse spacing

- Morse → Text

- Validates characters (only ., -, and spaces)

- Splits letters and words using Morse spacing rules

- Handles invalid sequences gracefully

- Outputs uppercase English text


## 🛠️ Tech Stack

| Layer | Tools |
|-------|-------|
| Backend | Python, Flask, WTForms |
| Frontend | Bootstrap 5, custom CSS |
| Deployment | Netlify |
| Version Control | Git + GitHub |


📦 Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO

Create a virtual environment:

python3 -m venv venv
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows

Install dependencies:

pip install -r requirements.txt

Run the app:

flask run

📁 Project Structure

project/
│
├── app.py
├── forms.py
├── morse.py
├── requirements.txt
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── styles.css
│   └── images/
│       └── background.jpg
│
└── README.md

🧪 Testing

You can test conversions directly in the UI or by calling the functions in morse.py:

from morse import encode, decode

encode("HELLO WORLD")
decode(".... . .-.. .-.. ---   .-- --- .-. .-.. -..")

📜 License

MIT License — feel free to use, modify, and build on this project.

🙌 Credits

Background photo by Matthijs van Heerikhuize on Unsplash."# morseconversion" 
