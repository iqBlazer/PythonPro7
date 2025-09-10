import random

m = int(input("Введите количество строк m: "))
n = int(input("Введите количество столбцов n: "))

matrix = []
for i in range(m):
    row = []
    for j in range(n):

        row.append(round(random.uniform(0, 100), 2))
    matrix.append(row)


print("\nИсходная матрица:")
for row in matrix:
    print([f"{x:2.2f}" for x in row])


flat_list = []
for i in range(m):
    for j in range(n):
        flat_list.append(matrix[i][j])


flat_list.sort(reverse=True)


index = 0
for i in range(m):
    for j in range(n):
        matrix[i][j] = flat_list[index]
        index += 1


print("\nМатрица после сортировки по убыванию (обход по строкам):")
for row in matrix:
    print([f"{x:2.2f}" for x in row])
