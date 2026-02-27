#ASSIGNMENT NO 03 

#QUESTION NO 01
fruit= {"MELON", "ORANGE", "LICHEE", "BANANA", "PLUM"}
fruit.add("STRAWBERRY")
fruit.remove("ORANGE")
print(fruit)

##QUESTION NO 02
# set1 = {2,4,6,8}
# set2 = {1,2,3,9}
set1 = {2,4,6,8}
set2 = {1,2,3,9}
union=set1.union(set2)
intersaction=set1.intersection(set2)
print("Union=",union)
print("Intersaction=",intersaction)


#TUPLE QUESTION
#QUESTION NO 01
num=(10, 20,30,40,50)
print(num[0], num[-1])

#QUESTION NO 02
tuple=(10,20,30,40,50)
print(sum(tuple))

#QUESTION NO 03
tuple=(1,2,3)
try:
    tuple[1]=5
    Exception TypeError as e:
    print("Error:", e)
#Note: Error will occur because Tuple is immutable. i:e we cannot change elements of it.


#LIST QUESTION 
#QUESTION NO 01
cities = ["KARACHI", "MARDAN", "SWAT", "PESHAWAR", "NOWSHERA"]
cities.append("MALAKAND")
cities.insert(1, "TARUJABA")
print(cities)

#QUESTION NO 02
NUMBER = [2, 4, 6, 8, 10]
for i in range(len(NUMBER)):
    NUMBERS[i] = NUMBER[i] * 2
print(NUMBERS)


#DICTIONARY QUESTION
#QUESTION NO 01
mark = {"ENGLISH": 92, "ALGEBRA": 98, "CIVICS": 97}
print("ENGLISH Marks:", marks["ENGLISH"])

#QUESTION NO 02
MARKS = {"ENGLISH": 92, "ALGEBRA": 98, "CIVICS": 97}
marks["English"] = 82
marks["Computer"] = 88
print(MARKS)

# Subject: Marks
for subject, mark in marks.items():
    print(f"{subject}: {mark}")

# Mini Project (Week 3)
# STUDENT RESULT MANAGER
marks = {}

marks["MATH"] = int(input("ENTER MATHS MARKS: "))
marks["ENGLISH"] = int(input("ENTER ENGLISH MARKS: "))
marks["SCIENCE"] = int(input("ENTER SCIENCE MARKS: "))

total = sum(marks.values())
average = total / len(marks)

print("TOTAL MARKS:", total)
print("AVERAGE MARKS:", average)

if average >= 80:
    grade = "A"
elif average >= 60:
    grade = "B"
else:
    grade = "C"

print("Grade:", grade)

