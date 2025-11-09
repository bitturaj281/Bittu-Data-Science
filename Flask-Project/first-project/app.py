from flask import Flask
app=Flask(__name__)
@app.route("/")
def hello():
    return "Hello world From Flask"

    
@app.route("/home")
def home():
    return "I am in home page"

@app.route("/company")
def company():
    return "I am in company detail page"

@app.route("/manager")
def manager():
    return "I am in manager detail page"

@app.route("/employee")
def employee():
    return "I am in employee detail page"

@app.route("/hr")
def hr():
    return "I am in hr detail page"

@app.route("/product")
def product():
    return "I am in product page"

@app.route("/contact")
def contact():
    return "I am in contact page"

@app.route("/about")
def about():
    return "I am in contact page"

@app.route("/info")
def info():
    return "I am in info page"

if __name__=="__main__":
    app.run(debug=True)