from flask import Flask, request
import flask

app = Flask(__name__)


@app.post("/add")
def add():
    ip = request.get_json()
    res = ip["num1"] + ip["num2"]
    # return {"result": res}
    return flask.jsonify({"result": res})


if __name__ == '__main__':
    app.run(debug=True)