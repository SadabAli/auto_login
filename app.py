from flask import Flask, render_template, request
import random
import string

app = Flask(__name__)

def random_string(length):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@app.route("/", methods=["GET"])
def login_page():
    username = random_string(8)
    password = random_string(10)
    return render_template(
        "login.html",
        username=username,
        password=password
    )

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    print("Received credentials:")
    print("Username:", username)
    print("Password:", password)

    return "Auto Login Successful"

if __name__ == "__main__":
    app.run(debug=True)
