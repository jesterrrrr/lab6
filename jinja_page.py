from flask import Flask, render_template

app = Flask(__name__)

STUDENTS = [
    {"name": "Иван", "group": "221141", "grade": 5},
    {"name": "Анна", "group": "221141", "grade": 4},
    {"name": "Пётр", "group": "221142", "grade": 3},
    {"name": "Мария", "group": "221142", "grade": 5},
]


@app.route("/")
def index():
    return render_template(
        "students.html",
        title="Список студентов",
        students=STUDENTS,
        good_students=sum(1 for s in STUDENTS if s["grade"] >= 4),
    )


if __name__ == "__main__":
    app.run(debug=True)
