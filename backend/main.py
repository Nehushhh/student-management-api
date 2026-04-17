from fastapi import FastAPI
from database import students_collection
from schemas import Student
from bson import ObjectId

app=FastAPI()

@app.get("/")
def home():
    return {"message":"MongoDB Connected"}


#get all Students
@app.get("/students")
def get_students():
    data=[]
    for student in students_collection.find():
        student["_id"]=str(student["_id"])
        data.append(student)
    return data

#add student
@app.post("/students")
def add_student(student:Student):
    result=students_collection.insert_one(student.dict())
    return {
        "message":"Student Added",
        "id":str(result.inserted_id)

    }


#get by id student
@app.get("/students/{id}")
def get_student(id:str):
    student=students_collection.find_one({"_id":ObjectId(id)})
    if student:
        student["_id"]=str(student["_id"])
        return student
    return {"message":"student not found"}


#update student
@app.put("/students/{id}")
def update_student(id:str,student:Student):
    students_collection.update_one(
        {"_id":ObjectId(id)},
        {"$set":student.dict()}
    )
    return {"message":"student updated"}


#Delete Record
@app.delete("/students/{id}")
def delete_student(id:str):
    students_collection.delete_one({"_id":ObjectId(id)})
    return {"message":"student Deleted"}