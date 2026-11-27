



student={
    'id ': 1,
    'name':'Ali',
    'age': 12, 
    'password':"ali123"
}


print(student.keys())
print(student.values())

print(student.items())



student.update({"age":20})
student.update({"name":"Sami", "age": 30, 'password':'alivaliyev1212'})
print(student)

student.pop("age")
print(student)



print(student)

student.copy()

print(student)