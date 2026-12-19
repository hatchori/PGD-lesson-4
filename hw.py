import random

marks = []
List_A = []
List_B = []
List_C = []

for i in range(20):
    mark = random.randint(0, 100)
    marks.append(mark)

for i in range(len(marks)):
    if marks[i] <= 30:
        List_A.append(marks[i])
    elif marks[i] <= 69:
        List_B.append(marks[i])
    else:
        List_C.append(marks[i])

print("All marks:", marks)
print("List_A (<= 30):", List_A)
print("List_B (31 - 69):", List_B)
print("List_C (>= 70):", List_C)