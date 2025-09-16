import numpy as np

def input_matrix(name):
    print(f"Enter the dimensions of matrix {name} (rows columns): ")
    rows, cols = map(int, input().split())
    print(f"Enter the elements of matrix {name} row-wise (space separated):")
    matrix = []
    for _ in range(rows):
        row = list(map(float, input().split()))
        if len(row) != cols:
            raise ValueError("Number of elements in the row does not match columns")
        matrix.append(row)
    return np.array(matrix)
 
def print_matrix(matrix):
    for row in matrix:
        print(' '.join(map(lambda x: f"{x:.2f}", row)))

def main():
    try:
        A = input_matrix('A')
        B = input_matrix('B')

        print("\nMatrix A:")
        print_matrix(A)
        print("\nMatrix B:")
        print_matrix(B)

        while True:
            print("\nChoose operation to perform: ")
            print("1. Addition (A + B)")
            print("2. Subtraction (A - B)")
            print("3. Multiplication (A * B)")
            print("4. Division (A * inv(B))")
            print("5. Exit")

            choice = input("Enter choice (1-5): ")

            if choice == '1':
                if A.shape != B.shape:
                    print("Addition not possible: Matrices dimensions do not match.")
                else:
                    result = A + B
                    print("\nResult of A + B:")
                    print_matrix(result)

            elif choice == '2':
                if A.shape != B.shape:
                    print("Subtraction not possible: Matrices dimensions do not match.")
                else:
                    result = A - B
                    print("\nResult of A - B:")
                    print_matrix(result)

            elif choice == '3':
                if A.shape[1] != B.shape[0]:
                    print("Multiplication not possible: Columns of A must equal rows of B.")
                else:
                    result = A.dot(B)
                    print("\nResult of A * B:")
                    print_matrix(result)

            elif choice == '4':
                if B.shape[0] != B.shape[1]:
                    print("Division not possible: Matrix B must be square to invert.")
                else:
                    try:
                        B_inv = np.linalg.inv(B)
                        if A.shape[1] != B_inv.shape[0]:
                            print("Division not possible: Columns of A must equal rows of inv(B).")
                        else:
                            result = A.dot(B_inv)
                            print("\nResult of A * inv(B):")
                            print_matrix(result)
                    except np.linalg.LinAlgError:
                        print("Division not possible: Matrix B is singular (not invertible).")

            elif choice == '5':
                print("Exiting program.")
                break
            else:
                print("Invalid choice! Please enter 1 to 5.")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
