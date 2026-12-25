#Question 1-3
age = 14
height = 148.4
complex_number = 6 + 12j

#Question 4
base = int(input("Enter base: "))
height = int(input("Enter height: "))
print(f"The area of the triangle is {0.5 * base * height}")

#Question 5
a = int(input("Enter side a: "))
b = int(input("Enter side b: "))
c = int(input("Enter side c: "))
print(f"The perimeter of the triangle is {a + b + c}")

#Question 6
length = int(input())
width = int(input())
print(f"The area of the rectangle is {length * width}")
print(f"The perimeter of the rectangle is {2 * (length + width)}")

#Question 7
radius = int(input())
print(f"There area of the circle is {3.14 * radius * radius}")
print(f"There circumference of the circle is {2 * 3.14 * radius}")

#Question 8
slope = 2
y_intercept = -2
x_intercept = 1

#Question 9
slope2 = (10 - 2) / (6 - 2)
euclidean_distance = (((6 - 2)**2) + ((10 - 2)**2))**0.5
print(slope, euclidean_distance)

#Question 10
print(slope == slope2)

#Question 11
x = -3 # x = -3 when y = 0
y = (x**2) + (6 * x) + 9
print(y)

#Question 12
print(len("python") > len("dragon"))

#Question 13
print("on" in ("python" and "dragon"))

#Question 14
print("jargon" in "I hope this course is not full of jargon.")

#Question 16
print(float(len("python")))
print(str(len("python")))

#Question 17
num = int(input())
if num % 2 == 0:
    print(f"{num} is even")

#Question 18
print(7 // 3 == int(2.7))

#Question 19
print(type("10") == type(10))

#Question 20
print(int(9.8) == 10)

#Question 21
hours = int(input())
rate_per_hour = int(input())
print(f"Your weekly earning is {hours * rate_per_hour}")

#Question 22
years = int(input())
print(f"You haved lives for {years * 31536000} seconds")

#Question 23
print([
    [1, 1, 1, 1, 1],
    [2, 1, 2, 4, 8],
    [3, 1, 3, 9, 27],
    [4, 1, 4, 16, 64],
    [5, 1, 5, 25, 125]
])