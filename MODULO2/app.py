from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return "<h1>este es mi primer mundo de flask</h1>"
