from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Hello from Jenkins CI/CD!</h1>
    <h2>Hello from second test!</h>
    <p>Приложението е билднaто и деплойнато автоматично чрез Docker и Jenkins.</p>
    """

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)