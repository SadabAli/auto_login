from flask import Flask, render_template, request, redirect, url_for
import random
import string

app = Flask(__name__)

def random_string(length):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@app.route("/", methods=["GET"])
def index():
    username = random_string(8)
    password = random_string(10)
    return render_template(
        "index.html",
        username=username,
        password=password
    )

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    print("Auto Login Attempt")
    print("Username:", username)
    print("Password:", password)
    print("-" * 30)

    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
