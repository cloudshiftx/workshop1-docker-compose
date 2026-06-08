from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/courses')
def courses():
    return jsonify({
        "api": "API 2",
        "message": "Course Service Running"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)
