from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Welcome to my DevOps Lab!</h1><p>My Flask app is running.</p>"

@app.route("/about")
def about():
    return "<h1>About</h1><p>Flask demo app exposed with ngrok. Built while learning DevOps.</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
