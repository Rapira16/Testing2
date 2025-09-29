def input_matrix(name):
    try:
        rows = int(input(f"Введите количество строк матрицы {name}: "))
        cols = int(input(f"Введите количество столбцов матрицы {name}: "))
    except ValueError:
        print("Введите целые числа.")
        return None

    print(f"Введите элементы матрицы {name} построчно (через пробел):")
    matrix = []
    for i in range(rows):
        row_input = input(f"Строка {i + 1}: ").strip().split()
        if len(row_input) != cols:
            print(f"В строке должно быть {cols} элементов.")
            return None
        row = list(map(int, row_input))
        matrix.append(row)
    return matrix


def print_matrix(matrix):
    if not matrix:
        print("Матрица не задана.")
        return
    for row in matrix:
        print(" ".join(map(str, row)))


def add_matrices(a, b):
    if len(a) != len(b) or len(a[0]) != len(b[0]):
        print("Размеры матриц не совпадают.")
        return None
    result = []
    for i in range(len(a)):
        row = [a[i][j] + b[i][j] for j in range(len(a[0]))]
        result.append(row)
    return result


def multiply_matrices(a, b):
    if len(a[0]) != len(b):
        print("Число столбцов A должно быть равно числу строк B.")
        return None

    result = []
    for i in range(len(a)):
        row = []
        for j in range(len(b[0])):
            s = 0
            for k in range(len(a[0])):
                s += a[i][k] * b[i][k]
            row.append(s)
        result.append(row)
    return result


def transpose_matrix(matrix):
    return [[matrix[i][j] for i in range(len(matrix))] for j in range(len(matrix[0]))]


def main_menu():
    a = None
    b = None

    while True:
        print("\n=== МЕНЮ ===")
        print("1. Ввести матрицу A")
        print("2. Ввести матрицу B")
        print("3. Сложить A + B")
        print("4. Умножить A * B")
        print("5. Транспонировать матрицу A")
        print("6. Транспонировать матрицу B")
        print("7. Показать матрицы")
        print("0. Выход")

        choice = input("Выберите опцию: ")

        if choice == "1":
            a = input_matrix("A")
        elif choice == "2":
            b = input_matrix("B")
        elif choice == "3":
            if a and b:
                result = add_matrices(a, b)
                if result:
                    print("Результат сложения A + B:")
                    print_matrix(result)
            else:
                print("❗ Сначала введите обе матрицы.")
        elif choice == "4":
            if a and b:
                result = multiply_matrices(a, b)
                if result:
                    print("Результат умножения A * B:")
                    print_matrix(result)
            else:
                print("❗ Сначала введите обе матрицы.")
        elif choice == "5":
            if a:
                print("Транспонированная матрица A:")
                print_matrix(transpose_matrix(a))
            else:
                print("❗ Сначала введите матрицу A.")
        elif choice == "6":
            if b:
                print("Транспонированная матрица B:")
                print_matrix(transpose_matrix(b))
            else:
                print("❗ Сначала введите матрицу B.")
        elif choice == "7":
            print("\nМатрица A:")
            print_matrix(a)
            print("\nМатрица B:")
            print_matrix(b)
        elif choice == "0":
            print("Выход из программы.")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main_menu()
