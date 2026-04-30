from flask import Flask
import threading
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Elite Sniper Bot is 24/7 Running!", 200

def run_uptime_server():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

def start_uptime():
    t = threading.Thread(target=run_uptime_server)
    t.start()
