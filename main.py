from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app = FastAPI()

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database=ur_db",
        port=3306
    )

class Student(BaseModel):
    name: str
    age: int

@app.post("/students")
def insert_student(student: Student):
    db = get_db()
    cursor = db.cursor()

    sql = "INSERT INTO st_datas (name, age) VALUES (%s, %s)"
    cursor.execute(sql, (student.name, student.age))
    db.commit()

    cursor.close()
    db.close()

    return {"message": "Student added"}

@app.get("/students")
def view_students():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM st_datas")
    data = cursor.fetchall()

    cursor.close()
    db.close()

    return data

@app.put("/students/{name}")
def update_student(name: str, age: int):
    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "UPDATE st_datas SET age = %s WHERE name = %s",
        (age, name)
    )
    db.commit()

    cursor.close()
    db.close()

    return {"message": "Student updated"}

@app.delete("/students/{name}")
def delete_student(name: str):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("DELETE FROM st_datas WHERE name = %s", (name,))
    db.commit()

    cursor.close()
    db.close()

    return {"message": "Student deleted"}
