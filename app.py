from flask import Flask, render_template, request
import random
import string
import re

app = Flask(__name__)

# Generate password
def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(characters) for _ in range(length))

# Check strength
def check_strength(password):
    if (len(password) >= 8 and
        re.search(r"[A-Z]", password) and
        re.search(r"[a-z]", password) and
        re.search(r"[0-9]", password) and
        re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)):
        return "Strong"
    elif len(password) >= 6:
        return "Medium"
    else:
        return "Weak"

@app.route('/', methods=['GET', 'POST'])
def index():
    password = ""
    strength = ""

    if request.method == 'POST':
        length = int(request.form['length'])
        password = generate_password(length)
        strength = check_strength(password)

    return render_template('index.html', password=password, strength=strength)

if __name__ == '__main__':
    app.run(debug=True)