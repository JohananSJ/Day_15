from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1> Home Page</h1>
    <p>Welcome to my Flask Backend Application.</p>
    <p>This project was developed as part of my Software Development Internship.</p>
    """

@app.route("/about")
def about():
    return """
    <h1> About</h1>
    <p>This project was built during Day 15 of my internship.</p>
    <p>Today I learned Flask, Routes, Request Handling, and JSON Responses.</p>
    """

@app.route("/contact")
def contact():
    return """
    <h1> Contact</h1>
    <p>Name: Johanan</p>
    <p>Email: johanan@gmail.com</p>
    """
@app.route("/api/student")
def student():

    return jsonify({
        "student_name": "Johanan",
        "internship_program": "Software Development Internship",
        "current_day": 15,
        "current_topic": "Backend Framework Introduction",
        "skills_learned": [
            "Python",
            "HTML",
            "CSS",
            "JavaScript",
            "GitHub",
            "Flask"
        ],
        "current_status": "Learning Flask Backend Development",
        "next_goal": "Build APIs and Connect Databases",
        "message": "Welcome to Johanan's Internship Learning API "
    })

if __name__ == "__main__":
    app.run(debug=True)