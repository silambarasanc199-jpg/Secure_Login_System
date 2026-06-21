from flask import Flask,request

app=Flask(__name__)

@app.route("/")
def home():
    return "Secure Login System"

@app.route("/login")
def login():
    user=request.args.get("user")
    return "Welcome "+str(user)

app.run()