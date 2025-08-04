from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return f"Deployed on AWS ECS 🚀 | ENV: {os.getenv('ENV', 'development')}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=80)
