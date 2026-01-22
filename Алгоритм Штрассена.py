def strassen(A, B):
    n = len(A)
    if n == 1:
        return [[A[0][0] * B[0][0]]]
    
    mid = n // 2
    
    # Разделяем матрицы
    A11 = [row[:mid] for row in A[:mid]]
    A12 = [row[mid:] for row in A[:mid]]
    A21 = [row[:mid] for row in A[mid:]]
    A22 = [row[mid:] for row in A[mid:]]
    
    B11 = [row[:mid] for row in B[:mid]]
    B12 = [row[mid:] for row in B[:mid]]
    B21 = [row[:mid] for row in B[mid:]]
    B22 = [row[mid:] for row in B[mid:]]
    
    # Считаем промежуточные значения
    M1 = strassen(add(A11, A22), add(B11, B22))
    M2 = strassen(add(A21, A22), B11)
    M3 = strassen(A11, sub(B12, B22))
    M4 = strassen(A22, sub(B21, B11))
    M5 = strassen(add(A11, A12), B22)
    M6 = strassen(sub(A21, A11), add(B11, B12))
    M7 = strassen(sub(A12, A22), add(B21, B22))
    
    # Собираем результат
    C11 = add(sub(add(M1, M4), M5), M7)
    C12 = add(M3, M5)
    C21 = add(M2, M4)
    C22 = add(sub(add(M1, M3), M2), M6)
    
    # Объединяем в одну матрицу
    result = []
    for i in range(mid):
        result.append(C11[i] + C12[i])
    for i in range(mid):
        result.append(C21[i] + C22[i])
    
    return result

def add(A, B):
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]

def sub(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]

def input_matrix(size):
    matrix = []
    print(f"Введите матрицу {size}x{size} (построчно, числа через пробел):")
    for i in range(size):
        while True:
            try:
                row = list(map(int, input(f"Строка {i+1}: ").split()))
                if len(row) != size:
                    print(f"Нужно {size} чисел!")
                    continue
                matrix.append(row)
                break
            except:
                print("Ошибка! Введите числа через пробел")
    return matrix

def print_matrix(matrix):
    for row in matrix:
        print(" ".join(map(str, row)))

def main():
    print("Алгоритм Штрассена для умножения матриц")
    print("Матрицы должны быть квадратными (2, 4, 8, ...)")
    
    while True:
        try:
            n = int(input("Введите размер матриц (2, 4, 8, 16...): "))
            if n < 2:
                print("Минимальный размер - 2")
                continue
            if n & (n-1) != 0:  # Проверка на степень двойки
                print("Размер должен быть степенью двойки!")
                continue
            break
        except:
            print("Ошибка! Введите число")
    
    print("\nПервая матрица:")
    A = input_matrix(n)
    
    print("\nВторая матрица:")
    B = input_matrix(n)
    
    print("\nРезультат умножения:")
    result = strassen(A, B)
    print_matrix(result)

if __name__ == "__main__":
    main()