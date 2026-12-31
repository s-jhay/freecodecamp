"""
Guided build out of an exercise showing different basic variables in Python, 
 as well as using type() tio get data type information and isinstance() to 
 check data types.
"""
name = 'Alice'
print(name, type(name))

is_student = True
print(is_student, type(is_student))

age = 20
print(age, type(age))

score = 80.5
print(isinstance(score, float))
print(score, type(score))
