from flask import Flask, render_template
import requests

app = Flask(__name__)

@app.route('/')
def home():
    api1 = requests.get("http://api1:5000/students").json()
    api2 = requests.get("http://api2:5001/courses").json()

    return render_template("index.html", api1=api1, api2=api2)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
