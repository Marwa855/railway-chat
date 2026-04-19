import os
from flask import Flask, render_template
from flask_socketio import SocketIO, send
from datetime import datetime

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

# 👤 user page
@app.route("/")
def client():
    return render_template("client.html")

# 🧑‍💻 admin page
@app.route("/admin")
def admin():
    return render_template("admin.html")

# 💬 chat handler with timestamp
@socketio.on("message")
def handle(msg):
    now = datetime.now().strftime("%H:%M:%S")
    full_msg = f"[{now}] {msg}"
    print(full_msg)
    send(full_msg, broadcast=True)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    socketio.run(app, host="0.0.0.0", port=port)