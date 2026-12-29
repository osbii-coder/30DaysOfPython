# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

'''LEVEL 1'''

#Question 1 - 5
print(len(it_companies))
it_companies.add('Twitter')
it_companies.update(['LinkedIn', 'Nvidia', 'Samsung'])
it_companies.remove("IBM")
#remove() brings up an error if the item doest not exist but discard() will not

'''LEVEL 2'''

#Question 1 - 7 except 5
C = A.union(B)
print(A.intersection(B))
print(A.issubset(B))
print(A.isdisjoint(B))
print(A.symmetric_difference(B))
del A
del B
del C

'''LEVEL 3'''

#Question 1
ages = set(age)
print(len(age))
print(len(ages))
#The length of the list is greater than the length of the set because the list contains duplicate values while the set contains only unique values.

#Question 2
'''A string cannot be changed when created. A list can be changed when created.
A tuplee cannot be changed sfter its created and  a set can be change after its
created'''

#Question 3
sentence = "I am a teacher and I love to inspire and teach people." 
words = sentence.split()
set_words = set(words)
unique_words = len(set_words)
print(unique_words)