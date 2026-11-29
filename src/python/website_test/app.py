from asgiref.wsgi import WsgiToAsgi
from flask import Flask, render_template, request
import uvicorn

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def hello():
    name = request.form.get("name", "").strip() if request.method == "POST" else ""
    return render_template("index.html", name=name)


asgi_app = WsgiToAsgi(app)

if __name__ == "__main__":
    uvicorn.run(asgi_app, host="127.0.0.1", port=8000)
