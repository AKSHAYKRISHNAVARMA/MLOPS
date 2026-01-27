import flask
from flask import Flask, render_template, url_for, redirect, request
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
@app.route("/form", methods=["GET","POST"])
def form():
    if flask.request.method == "POST":
        name = flask.request.form.get("name")
        return f"<h1>Hello, {name}!</h1>"
    return '''
        <form method="POST">
            Name: <input type="text" name="name">
            <input type="submit" value="Submit">
        </form>
    '''
##Variable rule : passing variable to the route(just do /user/akshay)
@app.route("/user/<username>")
def show_user_profile(username):
    return f"User: {username}"
@app.route("/score/<int:score>")
def show_score(score):
    res=""
    if score>=50:
        res="Pass"
    else:
        res="Fail"
    return render_template("result.html", result=res)
## Jinja2 template : we can execute the python code in the html using jinja2 template engine
'''
{{}} expressions to print output
{% %} statements to execute code ex: for loop, if else
{# #} comments
'''
@app.route("/result/<int:score>")
def result(score):
    res=""
    if score>=50:
        res="Pass"
    else:
        res="Fail"
    return render_template("result.html", score=score, result=res)
@app.route("/resulthtml/<int:score>")
def resulthtml(score):
    return render_template("result1.html", score=score)
## dynamic URL routing

@app.route("/finalresult",methods=["GET","POST"])
def finalresult():
    final=0
    if request.method=="POST":
        math=flask.request.form.get("math")
        science=flask.request.form.get("science")
        english=flask.request.form.get("english")
        final=int((int(math)+int(science)+int(english))/3)
    else:
        return render_template("getresult.html")
    return redirect(url_for("result", score=final))  #redirects to the resul route with score
if __name__ == "__main__":
    app.run(debug=True)  # Runs the application on the local development server, if debug = false you need to restart again and again to see changes