from flask import Flask, render_template

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html")

# Contact page
@app.route("/about")
def contact():
    return render_template("contact.html")

# Projects page
@app.route("/myprojects")
def projects():
    projects = ["Snapfeast - recipe generating app",
    "Personal Portfolio Website"]
    return render_template("projects.html", 
                           projs=projects,
                           sunny=False)


if __name__ == "__main__":
    app.run(debug=True)