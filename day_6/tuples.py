'''LEVEL 1'''

#Question 1
tpl = ()

#Question 2 - 5
sisters = ("Alice", "Beth", "Cathy")
brothers = ("David", "Ethan", "Frank")
siblings = sisters + brothers
print(len(siblings))
family_members = list(siblings)
family_members.append("Cylde")
family_members.append("Bonnie")
family_members = tuple(family_members)

'''LEVEL 2'''

#Question 1
sibs = family_members[0:6]
parents = family_members[6:]

#Question 2 - 6
fruits = ("apple", "banana", "cherry")
vegetables = ("carrot", "broccoli", "spinach")
animal_products = ("milk", "cheese", "eggs")
food_stuff_tp = fruits + vegetables + animal_products
food_stuff_lt = list(food_stuff_tp)
print(food_stuff_lt[len(food_stuff_lt)//2])
print(food_stuff_lt[0:3], food_stuff_lt[-3:])
del food_stuff_tp

#Question 7
nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print("Estonia" in nordic_countries)
print("Iceland" in nordic_countries)