def parse_num(s):
    return float(s) if "." in s else int(s)

def read_matrix(prompt_size, prompt_mat):
    n, m = map(int, input(prompt_size).split())
    print(prompt_mat)
    return [list(map(parse_num, input().split())) for _ in range(n)], n, m

def print_matrix(mat):
    print("The result is:")
    for row in mat:
        print(*row)

def determinant(mat):
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    total = 0
    for c in range(n):
        minor = [row[:c] + row[c + 1:] for row in mat[1:]]
        total += ((-1) ** c) * mat[0][c] * determinant(minor)
    return total

def inverse_matrix(mat):
    n = len(mat)
    det = determinant(mat)
    if det == 0:
        return None
    if n == 1:
        return [[round(1 / mat[0][0], 2)]]
    cofactors = []
    for r in range(n):
        cofactor_row = []
        for c in range(n):
            minor = [row[:c] + row[c + 1:] for i, row in enumerate(mat) if i != r]
            cofactor_row.append(((-1) ** (r + c)) * determinant(minor))
        cofactors.append(cofactor_row)
    adj = [[cofactors[j][i] for j in range(n)] for i in range(n)]
    inv = []
    for row in adj:
        formatted_row = []
        for val in row:
            num = round(val / det, 2)
            if num == 0:
                num = 0
            formatted_row.append(num)
        inv.append(formatted_row)
    return inv

while True:
    print("\n1. Add matrices\n2. Multiply matrix by a constant\n3. Multiply matrices\n4. Transpose matrix\n5. Calculate a determinant\n6. Inverse matrix\n0. Exit")
    choice = input("Your choice: ")
    if choice == "0":
        break
    elif choice == "1":
        a, na, ma = read_matrix("Enter size of first matrix: ", "Enter first matrix:")
        b, nb, mb = read_matrix("Enter size of second matrix: ", "Enter second matrix:")
        if (na, ma) != (nb, mb):
            print("The operation cannot be performed.")
        else:
            print_matrix([[a[i][j] + b[i][j] for j in range(ma)] for i in range(na)])
    elif choice == "2":
        a, na, ma = read_matrix("Enter size of matrix: ", "Enter matrix:")
        c = parse_num(input("Enter constant: "))
        print_matrix([[x * c for x in row] for row in a])
    elif choice == "3":
        a, na, ma = read_matrix("Enter size of first matrix: ", "Enter first matrix:")
        b, nb, mb = read_matrix("Enter size of second matrix: ", "Enter second matrix:")
        if ma != nb:
            print("The operation cannot be performed.")
        else:
            res = [[sum(a[i][k] * b[k][j] for k in range(ma)) for j in range(mb)] for i in range(na)]
            print_matrix(res)
    elif choice == "4":
        print("\n1. Main diagonal\n2. Side diagonal\n3. Vertical line\n4. Horizontal line")
        t_choice = input("Your choice: ")
        a, n, m = read_matrix("Enter matrix size: ", "Enter matrix:")
        if t_choice == "1":
            res = [[a[j][i] for j in range(n)] for i in range(m)]
        elif t_choice == "2":
            res = [[a[n - 1 - j][m - 1 - i] for j in range(n)] for i in range(m)]
        elif t_choice == "3":
            res = [row[::-1] for row in a]
        elif t_choice == "4":
            res = a[::-1]
        print_matrix(res)
    elif choice == "5":
        a, n, m = read_matrix("Enter matrix size: ", "Enter matrix:")
        if n != m:
            print("The operation cannot be performed.")
        else:
            print(f"The result is:\n{determinant(a)}")
    elif choice == "6":
        a, n, m = read_matrix("Enter matrix size: ", "Enter matrix:")
        if n != m:
            print("This matrix doesn't have an inverse.")
        else:
            inv = inverse_matrix(a)
            if inv is None:
                print("This matrix doesn't have an inverse.")
            else:
                print_matrix(inv)
