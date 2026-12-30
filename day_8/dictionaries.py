#Question 1 + 2
dog = {
    "name" : "Jeff",
    "colour" : "brown",
    "breed" : "husky",
    "legs" : 4,
    "age" : 3
}

#Question 3
student = {
    "first_name" : "Bob",
    "last_name" : "Smith",
    "gender" : "male",
    "age" : 21,
    "is_married" : False,
    "skills" : ["Python", "JavaScript", "SQL"],
    "country" : "USA",
    "city" : "New York",
    "address" : {
        "street" : "123 Main St",
        "zipcode" : "10001"
    }
}
print(len(student))
print(type(student["skills"]))
student["skills"].append("C++")
student["skills"].append("Java")
print(student.keys())
print(student.values())
print(student.items())
student.pop("is_married")
del dog