from flask import Flask
from flask import render_template


# create application object
app = Flask(__name__)


@app.route("/")
def welcome():
    return "<h1>Welcome, User!!<h1>"


@app.route("/home")
def home():
    return """
    <html>
        <head>
            <title>Home</title>
        </head>
        <body>
            <h2>Web Programming in Python</h2>
            <p>
                In Python web programming can be done in multiple ways.
            </p>
            <ul>
                <li>Flask</li>
                <li>Jango</li>
            </ul>
        </body>
    </html>
    """


@app.route("/hello")
def hello():
    return render_template("hello.html", username="Nilesh")


@app.route("/products")
def products():
    product_list = [
        {"id": 1, "name": "Pen", "price": 20.0},
        {"id": 2, "name": "Pencil", "price": 5.0},
        {"id": 3, "name": "Eraser", "price": 2.0},
        {"id": 4, "name": "Notebook", "price": 80.0},
    ]
    return render_template("products.html", prodlist=product_list)


# start running the application
app.run(debug=True)
# default host=0.0.0.0 (accessible over all networks connected to the machine)
# default port=5000
# default debug=False (after any changes in code, need to restart appln. limited error info).
