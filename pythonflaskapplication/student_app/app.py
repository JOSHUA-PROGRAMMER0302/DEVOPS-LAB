from flask import Flask, render_template, request, redirect

app = Flask(__name__)

students = [
    {"name": "JOSH", "reg_no": 1034, "CGPA": 9.5},
    {"name": "Jeff", "reg_no": 6010, "CGPA": 2.5}
]

# Create route for root
@app.route("/")
def home():
    return render_template("index.html", students=students)

@app.route("/addStudent", methods=['POST'])
def save():
    student = {
        "name": request.form['name'],
        "reg_no": request.form['Reg_no'],
        "CGPA": request.form['cgpa']
    }
    students.append(student)
    return redirect('/')

@app.route('/delete/<student_name>')
def delete(student_name):
    global students
    students = [s for s in students if s['name'] != student_name]
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
