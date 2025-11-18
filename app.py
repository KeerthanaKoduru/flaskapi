from flask import Flask, request, jsonify, abort
from flask_sqlalchemy import SQLAlchemy 
from flask_migrate import Migrate 
from flask_cors import CORS 

app = Flask(__name__) 

CORS(app) 

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db' 
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False 

db = SQLAlchemy(app) 
migrate = Migrate(app, db)   


class Student(db.Model): 
    id = db.Column(db.Integer, primary_key=True) 
    name = db.Column(db.String(100), nullable=False) 
    marks = db.Column(db.Integer, nullable=False) 

    def to_dict(self): 
        return {"id": self.id, "name": self.name, "marks": self.marks} 

 
@app.route('/students', methods=['GET']) 
def get_students(): 
    students = Student.query.all() 
    return jsonify([s.to_dict() for s in students]) 

@app.route('/students/<int:id>', methods=['GET']) 
def get_student(id):
    student = db.session.get(Student, id)
    if student is None:
        abort(404)
    return jsonify(student.to_dict()) 

@app.route('/students', methods=['POST']) 
def add_student(): 
    data = request.get_json() 
    new_student = Student(name=data['name'], marks=data['marks']) 
    db.session.add(new_student) 
    db.session.commit() 
    return jsonify(new_student.to_dict()), 201 

@app.route('/students/<int:id>', methods=['PUT']) 
def update_student(id):
    student = db.session.get(Student, id)
    if student is None:
        abort(404)
    data = request.get_json() 
    student.name = data.get('name', student.name) 
    student.marks = data.get('marks', student.marks) 
    db.session.commit() 
    return jsonify(student.to_dict()) 

@app.route('/students/<int:id>', methods=['DELETE']) 
def delete_student(id):
    student = db.session.get(Student, id)
    if student is None:
        abort(404)
    db.session.delete(student) 
    db.session.commit() 
    return jsonify({"message": f"Student {id} deleted"}) 

@app.route('/students/maxmarks', methods=['GET']) 
def max_marks(): 
    max_val = db.session.query(db.func.max(Student.marks)).scalar() 
    students = Student.query.filter_by(marks=max_val).all() 
    return jsonify([s.to_dict() for s in students]) 

@app.route('/students/minmarks', methods=['GET']) 
def min_marks(): 
    min_val = db.session.query(db.func.min(Student.marks)).scalar() 
    students = Student.query.filter_by(marks=min_val).all() 
    return jsonify([s.to_dict() for s in students]) 

@app.route('/students/search/name/<string:name>', methods=['GET']) 
def search_name(name): 
    students = Student.query.filter(Student.name.ilike(f"%{name}%")).all() 
    return jsonify([s.to_dict() for s in students]) 

@app.route('/students/search/marks/<int:marks>', methods=['GET']) 
def search_marks(marks): 
    students = Student.query.filter_by(marks=marks).all() 
    return jsonify([s.to_dict() for s in students]) 

if __name__ == "__main__": 
    app.run(debug=True)

