from flask import Flask,request,jsonify
from flask_sqlalchemy import SQLAlchemy
import config

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = config.SQLALCHEMY_DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)  # Column not column
    name = db.Column(db.String(100), nullable=False)
    salary = db.Column(db.Integer, nullable=False)
    department = db.Column(db.String(100))

    def to_json(self):
        return{"id":self.id,"name":self.name,"salary":self.salary,"department":self.department}

# Create tables
with app.app_context():
    db.create_all()


@app.route('/add',methods=['POST'])
def add_emp():
    data=request.get_json()
    emp=Employee(name=data['name'],salary=data['salary'],department=data['department'])
    db.session.add(emp)
    db.session.commit()
    return jsonify({"msg":"Employee added successfully","emp":emp.to_json()}),201

@app.route('/get',methods=['GET'])
def get_emp():
    emps=Employee.query.all()
    return jsonify([emp.to_json() for emp in emps])

@app.route('/get/<int:id>',methods=['GET'])
def get_by_id(id):
    emp=Employee.query.get(id)
    if emp:
        return jsonify(emp.to_json())
    return jsonify({"msg":"employee not found"}),404

@app.route('/employee/<int:id>',methods=['DELETE'])
def delete_by_id(id):
    emp=Employee.query.get(id)
    if not emp:
        return jsonify({"msg":"employee not found"}),404
    db.session.delete(emp)
    db.session.commit()
    return jsonify({"msg":"employee deleted"})

@app.route('/update/<int:id>',methods=['PUT'])
def update_employee(id):
    emp=Employee.query.get(id)
    if not emp:
        return jsonify({"msg":"employee not found"}),404
    data=request.json
    emp.name=data["name"]
    emp.salary=data["salary"]
    emp.department=data["department"]
    db.session.commit()
    return jsonify({"msg":"employee updated successfully","employee":emp.to_json()})
    
if __name__=='__main__':
    app.run(debug=True)