from fastapi import FastAPI
import pymysql as db
from pydantic import BaseModel

app = FastAPI()

n1, n2 = 200, 100  # Global numbers

# ✅ DB connection function
def get_connection():
    return db.connect(
        host="localhost",
        user="root",
        password="fastapi@123"
    )

@app.get("/")
def hello():
    return {"message": "Hello, World!"}

@app.get("/add")
def add():
    return {"sum": n1 + n2}

@app.get("/subtract")
def subtract():
    return {"difference": n1 - n2}

@app.get("/multiply")
def multiply():
    return {"product": n1 * n2}

@app.get("/check_db")
def check_db():
    try:
        mydb = db.connect(
            host="localhost",
            user="root",
            password="fastapi@123",
            database="batch_82"
        )
        mydb.close()
        return {"status": "Database connection successful"}
    except Exception as e:
        return {"status": "Database connection failed", "error": str(e)}

@app.get("/fetch_all_db")
def fetch_all_db():
    mydb = get_connection()
    cursor = mydb.cursor()
    cursor.execute("SHOW DATABASES;")
    curr = cursor.fetchall()
    cursor.close()
    mydb.close()
    return {"databases": curr}

@app.get("/count_db")
def count_db():
    mydb = get_connection()
    cursor = mydb.cursor()
    cursor.execute("SHOW DATABASES;")
    curr = cursor.fetchall()
    cursor.close()
    mydb.close()
    return {"total_databases": len(curr)}

@app.get("/create_db")
def create_db():
    mydb = get_connection()
    cursor = mydb.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS datasciencedb;")
    cursor.close()
    mydb.close()
    return {"message": "Database created successfully"}

@app.get("/create_table")
def create_table():
    mydb = get_connection()
    cursor = mydb.cursor()
    cursor.execute("USE datasciencedb;")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            salary FLOAT NOT NULL
        );
    """)
    cursor.close()
    mydb.close()
    return {"message": "Table created successfully"}

# ✅ Model for employee insert
class Employee(BaseModel):
    name: str
    salary: float

@app.post("/insert_employee")
def insert_employee(emp: Employee):
    mydb = get_connection()
    cursor = mydb.cursor()
    cursor.execute("USE datasciencedb;")
    cursor.execute("INSERT INTO employees (name, salary) VALUES (%s, %s);",
                   (emp.name, emp.salary))
    mydb.commit()
    cursor.close()
    mydb.close()
    return {"message": "Employee inserted successfully"}

@app.get("/fetch_employees")
def fetch_employees():
    mydb = get_connection()
    cursor = mydb.cursor()
    cursor.execute("USE datasciencedb;")
    cursor.execute("SELECT * FROM employees;")
    data = cursor.fetchall()
    cursor.close()
    mydb.close()
    return {"employees": data}

@app.delete("/delete_employee/{emp_id}")
def delete_employee(emp_id: int):
    mydb = get_connection()
    cursor = mydb.cursor()
    cursor.execute("USE datasciencedb;")
    cursor.execute("DELETE FROM employees WHERE id = %s;", (emp_id,))
    mydb.commit()
    cursor.close()
    mydb.close()
    return {"message": f"Employee with id {emp_id} deleted successfully"}

# ✅ FINAL RUN BLOCK
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)
