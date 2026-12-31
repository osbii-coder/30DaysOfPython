'''LEVEL 1'''

#Question 1
age = int(input("Enter your age: "))
if age >= 18:
    print("You are old enough to drive.")
else:
    print(f"You need {18 - age} more years to learn to drive.")

#Question 2
my_age = 14
your_age = int(input("Enter your age: "))
if your_age > my_age:
    if your_age - my_age == 1:
        print("You are 1 year older then me.")
    else:
        print(f"You are {your_age - my_age} years older than me.")
elif my_age == your_age:
    print("You are the same age as me.")
else:
    if my_age - your_age == 1:
        print("You are 1 year younger then me.")
    else:
        print(f"You are {my_age - your_age} years younger than me.")

#Question 3
a = int(input("Enter number one: "))
b = int(input("Enter number two: "))
if a > b:
    print(f"{a} is greater than {b}")
elif a < b:
    print(f"{a} is smaller then {b}")
else:
    print(f"{a} is equal to {b}")

'''LEVEl 2'''

#Question 1
score = int(input("Enter your score: "))

if score > 90:
    print("A")
elif score > 80:
    print("B")
elif score > 70:
    print("C")
elif score > 60:
    print("D")
else:
    print("F")

#Question 2
month = input("Enter a month: ").lower().strip()

if month == "september" or month == "october" or month == "november":
    print("The season is Autumn.")
elif month == "december" or month == "january" or month == "february":
    print("The season is Winter.")
elif month == "march" or month == "april" or month == "may":
    print("the season is Spring.")
elif month == "june" or month == "july" or month == "august":
    print("the season is Summer.")

#Question 3
fruits = ['banana', 'orange', 'mango', 'lemon']
fruit = input("Enter a fruit: ").lower().strip()
if fruit in fruits:
    print('That fruit already exist in the list')
else:
    fruits.append(fruits)
    print(fruits)

'''LEVEL 3'''

#Question 1
person = {
    'first_name': 'Asabeneh',
    'last_name': 'Yetayeh',
    'age': 250,
    'country': 'Finland',
    'is_married': True,
    'skills': ['JavaScript', 'React', 'Node', 'MongoDB', 'Python'],
    'address': {
        'street': 'Space street',
        'zipcode': '02210'
    }
}

if "skills" in person:
    print(person["skills"][len(person["skills"])//2])
    if "Python" in person["skills"]:
        print(True)
    else:
        print(False)
    if "JavaScript" in person["skills"] and "React" in person["skills"]:
        print('He is a front end developer')
    elif "Node" in person["skills"] and "Python" in person["skills"] and "MongoDB" in person["skills"]:
        print('He is a backend developer')
    elif "React" in person["skills"] and "Node" in person["skills"] and "MongoDB" in person["skills"]:
        print('He is a fullstack developer')
    else:
        print('unknown title')
    if person["is_married"] == True and person["country"] == "Finland":
        print(f"{person["first_name"]} {person["last_name"]} lives in {person["country"]}. He is married.")
        