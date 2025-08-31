from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello, PaaS World! This is my first Python app."

if __name__ == "__main__":
    app.run(debug=True)
