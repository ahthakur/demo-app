import sqlite3
import subprocess
from flask import Flask, request

app = Flask(__name__)

@app.route("/ping")
def ping():
    host = request.args.get("host")
    return subprocess.check_output("ping -c 1 " + host, shell=True)

@app.route("/user")
def user():
    db = sqlite3.connect("app.db")
    name = request.args.get("name")
    return str(db.execute("SELECT * FROM users WHERE name = '%s'" % name).fetchall())
