import flask
from flask import Flask, render_template 
'''
Creates an instance of flask application which will act as a WSGI application.'''
app = Flask(__name__)

#basic route
@app.route("/") #decorator to define the route for the root URL
def home():
    return render_template("index.html")  #returns a simple string as the response
@app.route("/akshay") #decorator to define the route for the about URL
def akshay():
    return "<html><body><h1>Hello, Akshay!</h1></body></html>"
if __name__ == "__main__":
    app.run(debug=True)  # Runs the application on the local development server, if debug = false you need to restart again and again to see changes`