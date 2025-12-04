from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

students = {}

@app.route('/')
def home():
    return render_template('index.html', students=students)

@app.route('/add_student', methods=['POST'])
def add_student():
    name = request.form['name']
    age = int(request.form['age'])
    marks = float(request.form['marks'])
    
    students[name] = {'Age': age, 'Marks': marks}
    
    return redirect(url_for('home'))

@app.route('/update_marks', methods=['POST'])
def update_marks():
    name = request.form['name']
    new_marks = float(request.form['new_marks'])
    
    if name in students:
        students[name]['Marks'] = new_marks
    return redirect(url_for('home'))


@app.route('/delete_student', methods=['POST'])
def delete_student():
    name = request.form['name']
    
    if name in students:
        del students[name]
    
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)
