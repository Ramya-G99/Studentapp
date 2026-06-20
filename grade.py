from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Student Information System</h1>
    <p>Name: Joshitha</p>
    <p>Department: Computer Science</p>
    <p>College: XYZ Engineering College</p>
    <p>Semester: 8th</p>
    """

if __name__ == "__main__":
    app.run(debug=True)