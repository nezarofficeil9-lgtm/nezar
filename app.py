from flask import Flask, request, render_template_string
from werkzeug.security import generate_password_hash
import re

app = Flask(__name__)

users = {}

form_html = """
<form method="POST">
  Username: <input type="text" name="username"><br>
  Password: <input type="password" name="password"><br>
  <input type="submit">
</form>
<p>{{ message }}</p>
"""

def is_strong_password(password):
    if len(password) < 8:
        return False
    if not re.search(r"\d", password):
        return False
    if not re.search(r"[!@#$%^&*]", password):
        return False
    return True

@app.route("/", methods=["GET", "POST"])
def register():
    message = ""
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if not is_strong_password(password):
            message = "Weak password!"
        else:
            users[username] = generate_password_hash(password)
            message = "User registered securely!"

    return render_template_string(form_html, message=message)

if __name__ == "__main__":
    app.run(debug=True)
