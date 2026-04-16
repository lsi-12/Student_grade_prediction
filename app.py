from flask import Flask, render_template, request
from recommend import predict_grade, grade_label, risk_level, recommend_courses

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None

    if request.method == "POST":
        student_id = request.form.get("student")
        courses = request.form.get("courses")
        semester = int(request.form.get("semester"))

        completed = [c.strip() for c in courses.split(",")]
        next_course = completed[-1]

        score = predict_grade(student_id, next_course, semester)
        grade = grade_label(score)
        risk = risk_level(score)
        rec = recommend_courses(completed)

        result = {
            "score": score,
            "grade": grade,
            "risk": risk,
            "rec": rec
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    print("🔥 Server starting...")
    app.run(debug=True)