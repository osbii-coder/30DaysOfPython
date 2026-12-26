#Question 1 + 2
"Thirty" + "Days" + "Of" + "Python"
"Coding" + "For" + "All"

#Question 3 - 14
company = "Coding For All"
print(company)
print(len(company))
print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.swapcase())
print(company[7:])
print("Coding" in company)
print(company.replace("Coding", "Python"))
print(company.replace("All", "Everyone"))
print(company.split(" "))
print("Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon".split(","))

#Question 15 - 17
#"C"
#13
#" "

#Qestion 18
text = "Python For Everyone"
words = text.split()
acronym = words[0][0] + words[1][0] + words[2][0]
print(acronym)  # PFE

#Question 19
words2 = company.split()
acronym2 = words2[0][0] + words2[1][0] + words2[2][0]
print(acronym2)

#Question 20 + 21
print(company.find("C"))
print(company.find("F"))

#Question 22
print(company.find("I"))

#Question 23 - 26
print("You cannot end a sentence with because because because is a conjunction".find("because"))
print("You cannot end a sentence with because because because is a conjunction".rfind("because"))
sentence = "You cannot end a sentence with because because because is a conjunction"
print(sentence[sentence.find("because"):(sentence.rfind("because") + len("because"))])

#Question 28 + 29
print(company.startswith("Coding"))
print(company.endswith("coding"))

#Question 30
print('   Coding For All      '.strip())

#Question 31
print("thirty_days_of_python".isidentifier())
#thirty_days_of_python

#Question 32
libaries = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
joined_libaries = "# ".join(libaries)
print(joined_libaries)

#Question 33
print("I am enjoying this challenge.\nI just wonder what is next.")

#Question 34
print("Name\tAge\tCountry\tCity\nAsabeneh\t250\tFinland\tHelsinki")

#Question 35
radius = 10
area = 3.14 * radius ** 2
print("radius = 10\narea = 3.14 * radius ** 2")
print(f"The area of a circle with radius 10 is {int(area)} meters square.")

#Question 36
a = 8
b = 6
print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {(a / b):.2f}")
print(f"{a} % {b} = {a % b}")
print(f"{a} // {b} = {a // b}")
print(f"{a} ** {b} = {a ** b}")