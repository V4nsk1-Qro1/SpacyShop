from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    return "Servidor Flask funcionando ✅. Ve a /api/hello para probar la API."

@app.route("/api/hello")
def hello():
    return jsonify(message="Hola desde Flask en WSL 🚀")

@app.route("/api/time")
def time():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return jsonify(server_time=now)

@app.route("/api/user")
def user():
    return jsonify(user="v4nsk1", status="activo")

if __name__ == "__main__":
    app.run(port=5000, debug=True)
