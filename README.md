# flask-ngrok-lab

A small Flask app for practicing DevOps basics: Git, GitHub, Python
virtual environments, and exposing a local app to the internet with ngrok.

## Run locally

    git clone git@github.com:YOUR_USERNAME/flask-ngrok-lab.git
    cd flask-ngrok-lab
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python app.py

Open http://localhost:5000 and http://localhost:5000/about.

## Expose the app with ngrok

Create a free account at https://ngrok.com, copy your authtoken from the
dashboard, then install ngrok and add the token. The token is stored outside
this repository, so it is never committed.

    brew install ngrok
    ngrok config add-authtoken <YOUR_TOKEN>

Start Flask in one terminal and the tunnel in another:

    python app.py
    ngrok http 5000

Open the https://....ngrok-free.app address on the Forwarding line. Inspect
every request at http://127.0.0.1:4040.

Anyone with the link can reach the app, so stop the tunnel when you finish.
