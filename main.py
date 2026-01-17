from flask import Flask, render_template, redirect, url_for, session, request
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired, ValidationError
import os, re

app = Flask(__name__)
app.config['SECRET_KEY'] = 'q3546tyhgt3fwf4ygubn7tuyhdgtfs'

base_dir = os.path.dirname(__file__)

# Init letters and dicts

letters = [
    "A","B","C","D","E","F","G","H","I","J",
    "K","L","M","N","O","P","Q","R","S","T",
    "U","V","W","X","Y","Z"
]

morse = [
    ".-", "-...", "-.-.", "-..", ".", "..-.", "--.", "....", "..", ".---",
    "-.-", ".-..", "--", "-.", "---", ".--.", "--.-", ".-.", "...", "-",
    "..-", "...-", ".--", "-..-", "-.--", "--.."
]

alpha_morse_dict = dict(zip(letters, morse))
morse_alpha_dict = dict(zip(morse, letters))

# Functions

def get_code(phrase):
    converted = []
    for l in phrase:
        if l == " ":
            # Word break → three spaces in Morse
            converted.append("")  # placeholder for word break
        else:
            converted.append(alpha_morse_dict[l.upper()])

    # Join letters with spaces, but convert "" placeholders into 3 spaces
    morse_string = " ".join(converted)
    morse_string = morse_string.replace("  ", "   ")  # ensure triple-space word breaks
    return morse_string

    
def get_alpha(raw_words):
    decoded_words = []
    for w in raw_words:
        letters = w.split(" ")
        decoded_letters = [morse_alpha_dict[l] for l in letters if l != ""]
        decoded_words.append("".join(decoded_letters))
    return decoded_words

def validate_alpha(form, field):
    # Allow letters and spaces only
    if not re.fullmatch(r"[A-Za-z ]+", field.data):
        raise ValidationError("Only letters and spaces are allowed.")

def validate_morse(form, field):
    # Allow dots, dashes, and spaces only
    if not re.fullmatch(r"[.\- ]+", field.data):
        raise ValidationError("Only dots, dashes, and spaces are allowed.")

# Forms

class AlphaInForm(FlaskForm):
    alpha_text = StringField("Text to Convert", validators=[DataRequired(), validate_alpha])
    alpha_submit = SubmitField("Convert to Morse")


class MorseInForm(FlaskForm):
    morse_code = StringField("Code to Convert", validators=[DataRequired(), validate_morse])
    morse_submit = SubmitField("Convert to Alpha")


# Route(s?)
@app.route("/", methods=["GET", "POST"])
def home():
    alpha_in_form = AlphaInForm(formdata=None if request.method == "GET" else request.form)
    morse_in_form = MorseInForm(formdata=None if request.method == "GET" else request.form)

    # ALPHA → MORSE
    if alpha_in_form.alpha_submit.data and alpha_in_form.validate():
        session["result_code"] = get_code(alpha_in_form.alpha_text.data)
        return redirect(url_for("home"))

    if morse_in_form.morse_submit.data and morse_in_form.validate():
        raw_words = morse_in_form.morse_code.data.strip().split("   ")
        session["result_text"] = " ".join(get_alpha(raw_words))
        return redirect(url_for("home"))


    # GET request: pull results once
    result_code = session.pop("result_code", "")
    result_text = session.pop("result_text", "")

    return render_template(
        "index.html",
        alpha_in_form=alpha_in_form,
        morse_in_form=morse_in_form,
        result_code=result_code,
        result_text=result_text
    )



if __name__ == '__main__':
    app.run(debug=True)
