students = [
  {"name": "Hermione", "house": "Gryffindor"},
  {"name": "Harry", "house": "Gryffindor"},
  {"name": "Ron", "house": "Gryffindor"},
  {"name": "Draco", "house": "Slytherin"},
  {"name": "Padma", "house": "Ravenclaw"},
]

## List Comprehensions
# gryffindors = [
#   student["name"] for student in students if student["house"] == "Gryffindor"
# ]

## filter
# def is_gryffindor(s):
#   return s["house"] == "Gryffindor"

# gryffindors = filter(is_gryffindor, students)

# for gryffindor in sorted(gryffindors, key= lambda s: s["name"]):
#   print(gryffindor["name"])


## List Comprehensions
# students = ["Hermione", "Harry", "Ron"]

# gryffindors = [{"name": student, "house": "Gryffindor"} for student in students]
# gryffindors = {student: "Gryffindor" for student in students}

# print(gryffindors)

## enumerate
students = ["Hermione", "Harry", "Ron"]

for i, student in enumerate(students):
  print(i + 1, student)


## generators
