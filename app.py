from flask import Flask, render_template, request,redirect
import quiz

app = Flask(__name__)

# Home Page
@app.route("/")
def home():
    return render_template("index.html")

# Student Login Page
@app.route("/student")
def student():
    return render_template("student_login.html")

# Admin Login Page
@app.route("/admin")
def admin():
    return render_template("admin_login.html")

from flask import request, redirect

@app.route("/dashboard", methods=["POST","GET"])
def dashboard():
    if request.method=="POST":
       username = request.form["username"]
       password = request.form["password"]

       if username == "admin" and password == "admin123":
        return render_template("dashboard.html")
       else:
        return "<h2 style='text-align:center;color:red;'>Invalid Username or Password</h2>"
    return render_template("dashboard.html")

@app.route("/add")
def add():
    return render_template("add_question.html")


@app.route("/save_question", methods=["POST"])
def save_question():

    question = request.form["question"]
    option1 = request.form["option1"]
    option2 = request.form["option2"]
    option3 = request.form["option3"]
    option4 = request.form["option4"]
    answer = request.form["answer"]

    quiz.questions.append({
        "question": question,
        "option1": option1,
        "option2": option2,
        "option3": option3,
        "option4": option4,
        "answer": answer
    })

    return redirect("/dashboard")

@app.route("/view")
def view():
    return render_template("view_questions.html", questions=quiz.questions)

@app.route("/edit/<int:index>", methods=["GET","POST"])
def edit(index):

    if request.method == "POST":

        quiz.questions[index]["question"] = request.form["question"]
        quiz.questions[index]["option1"] = request.form["option1"]
        quiz.questions[index]["option2"] = request.form["option2"]
        quiz.questions[index]["option3"] = request.form["option3"]
        quiz.questions[index]["option4"] = request.form["option4"]
        quiz.questions[index]["answer"] = request.form["answer"]

        return redirect("/view")

    return render_template(
        "edit_question.html",
        question=quiz.questions[index]
    )


@app.route("/delete/<int:index>")
def delete(index):

    quiz.questions.pop(index)

    return redirect("/view")

@app.route("/quiz")
def quiz_page():
    return render_template("quiz.html", questions=quiz.questions)

@app.route("/result", methods=["POST"])
def result():

    score = 0
    total = len(quiz.questions)

    for i, q in enumerate(quiz.questions):

        answer = request.form.get(f"q{i}")

        if answer == q["answer"]:
            score += 1

    percentage = (score / total) * 100 if total > 0 else 0

    if percentage >= 40:
        status = "PASS"
    else:
        status = "FAIL"

    return render_template(
        "result.html",
        score=score,
        total=total,
        percentage=percentage,
        status=status
    )

if __name__ == "__main__":
    app.run(debug=True)