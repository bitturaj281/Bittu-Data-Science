from src.extensions import db

class Student(db.Model):
    __tablename__ = 'students'   # 👈 make sure this matches your table name

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    age = db.Column(db.Integer)
    department = db.Column(db.String(100))
    grade = db.Column(db.String(10))

    def __repr__(self):
        return f"<Student {self.name}>"
