a = [1, 2, "hi", True, False]

print(a[0])
print(a[-1])
print(len(a))
a.append("hello")
print(a[-1])
a.insert(4, "insert")
print(a)
a.pop()
print(a)
a.remove("hi")
print(a)
a.pop(3)
print(a)

food = ["bananas", "apples", "pancakes", "pizza", "spaghetti"]

print(food[0:3])
print(food[:3])
print(food[2:5])
print(food[2:])

#2D list

matrix=[[1,2,3],[4,5,6],[7,8,9]]

#list with smaller chunks inside
print("Number of rows: ", len(matrix))
print("Number of columns: ",len(matrix[0]))
print(matrix)

for i in range (3) :
    for j in range (3) :
        print(matrix[i][j], end=" ")
    print("\n")

print(matrix[1][1])
print(matrix[0][2])
# input from user
rows = int(input("How many rows would you like in your matrix? "))
cols = int(input("How many columns would you like in your matrix? "))

matrix1 = []

for i in range (rows) :
    tm = []
    for j in range (cols) :
        els = int(input("Enter the elements you want in your matrix: "))
        tm.append(els)
    matrix1.append(tm)
print(matrix1)

for i in range (3) :
    for j in range (3) :
        print(matrix1[i][j], end=" ")
    print("\n")
#matrix addition
matrixA = [[4,5], [7,8]]
matrixB = [[2,3], [1,9]]
result = [[0,0], [0,0]]

for i in range (0,2) :
    for j in range (0,2) :
        result[i][j] = matrixA[i][j] + matrixB[i][j]

print(result)
for i in range (0, 2) :
    for j in range (0, 2) :
        print(result[i][j], end=" ")
    print("\n")
#matrix subtraction
matrixC = [[4,6], [7,8]]
matrixD = [[2,1], [5,3]]
result1 = [[0,0], [0,0]]

for i in range (0,2) :
    for j in range (0,2) :
        result1[i][j] = matrixC[i][j] - matrixD[i][j]

print(result1)
for i in range (0, 2) :
    for j in range (0, 2) :
        print(result1[i][j], end=" ")
    print("\n")

#square matrix

uin = int(input("What dimension do you want the sq matrix to have? "))

matrix2 = []

for i in range (uin) :
    tmp = []
    for j in range (uin) :
        elements = int(input("What elements would you like to put in your matrix? "))
        tmp.append(elements)
    matrix2.append(tmp)
print(matrix2)
for i in range(uin):
    print(matrix2[i][i])

    