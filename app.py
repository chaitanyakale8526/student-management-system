from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
try:
    from openpyxl import Workbook
except ImportError:
    Workbook = None
import os

from database import (
    add_student,
    create_table,
    get_students,
    search_student,
    update_student,
    delete_student,
    get_total_students,
    get_average_marks,
    get_total_courses,
    get_total_countries,
)

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = "static/images/uploads"
app.secret_key = "student_management_secret"

create_table()

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add", methods=["GET", "POST"])
def add():

    if request.method == "POST":

        student_id = request.form["student_id"]
        name = request.form["name"]
        age = request.form["age"]
        course = request.form["course"]
        marks = request.form["marks"]
        phone = request.form["phone"]
        email = request.form["email"]
        address = request.form["address"]
        country = request.form["country"]
        photo = request.files["photo"]

        filename = ""

        if photo.filename != "":
            filename = secure_filename(photo.filename)
            
            photo.save(
                os.path.join(
                    app.config["UPLOAD_FOLDER"],
                    filename
                )
            )

        message = add_student(
            student_id,
            name,
            age,
            course,
            marks,
            phone,
            email,
            address,
            country,
            filename
        )

        flash(message)

        return redirect(url_for("add"))

    return render_template("add_student.html")
@app.route("/view")
def view():

    students = get_students()

    return render_template(
        "view_students.html",
        students=students
    )

@app.route("/search", methods=["GET", "POST"])
def search():

    student = None

    if request.method == "POST":

        student_id = request.form["student_id"]

        student = search_student(student_id)

    return render_template(
        "search_student.html",
        student=student
    )

@app.route("/update/<int:student_id>", methods=["GET", "POST"])
def update(student_id):
    student = search_student(student_id)

    if request.method == "POST":

        message = update_student(
            student_id,
            request.form["name"],
            request.form["age"],
            request.form["course"],
            request.form["marks"],
            request.form["phone"],
            request.form["email"],
            request.form["address"],
            request.form["country"]
        )

        flash(message)

        return redirect(url_for("view"))

    return render_template(
        "update_student.html",
        student=student
    )


@app.route("/student/<int:student_id>")
def student_profile(student_id):

    student = search_student(student_id)

    return render_template(
        "student_profile.html",
        student=student
    )

@app.route("/delete/<int:student_id>")
def delete(student_id):

    delete_student(student_id)

    flash("Student Deleted Successfully!")

    return redirect(url_for("view"))

@app.route("/dashboard")
def dashboard():
    
    return render_template(
        "dashboard.html",
        total_students=get_total_students(),
        average_marks=get_average_marks(),
        total_courses=get_total_courses(),
        total_countries=get_total_countries()
    )


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    return render_template("login.html")

@app.route("/idcard/<int:student_id>")
def id_card(student_id):

    student = search_student(student_id)

    return render_template(
        "id_card.html",
        student=student
    )

@app.route("/export_excel")
def export_excel():

    wb = Workbook()
    ws = wb.active

    ws.title = "Students"

    ws.append([
        "Student ID",
        "Name",
        "Age",
        "Course",
        "Marks",
        "Phone",
        "Email",
        "Address",
        "Country"
    ])

    students = get_students()

    for student in students:

        ws.append([
            student[0],
            student[1],
            student[2],
            student[3],
            student[4],
            student[5],
            student[6],
            student[7],
            student[8]
        ])

    wb.save("students.xlsx")

    return "Excel File Created Successfully!"

if __name__ == "__main__":
    app.run(debug=True)
    
    