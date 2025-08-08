# Author: Cullen Rance
# GitHub username: CRanc351
# Date: 08-08-2025
# Description: Two functions, the first multiplies two dot products and the second multiplies matrices.
# matrix_mult.py

def dot_prod(a, b):
    """
    Function Argument:
    Some lists of numbers, minimum of two lists.
    Function Return:
    Dot product of the lists.
    Calculates the dot product of two vectors given some list of numbers.
    """
    # Check if the vectors have the same length, if they do not raise an error. Since if the vectors aren't the same
    # you can't multiply each element.
    if len(a) != len(b):
        raise ValueError("The length of 'a' and 'b' must be the same.")

    # Calculates the sum of the products of corresponding elements, x being the first element and y being the second
    # element in whatever vector you're given. Zip then takes the elements from each vector and multiplies them together.
    # The sum then simply adds all of these together for each part of whatever vector you're given. Then you have the sum
    # And you're done.
    return sum(x * y for x, y in zip(a, b))


def matrix_mult(A, B):
    """
    Function Argument:
    Calculates the matrix product of two 2D matrices. Input being the first and second matrix.
    Function Return:
    Returns None if the matrices cannot be multiplied. Otherwise it gives us another matrix.
    """
    # Get dimensions of matrices A and B
    num_rows_A = len(A)
    if num_rows_A == 0:
        return []
    num_cols_A = len(A[0])
    # Finds the number of columns and rows in matrix A, we have to start at 0 and not 1 which was my mistake.

    num_rows_B = len(B)
    if num_rows_B == 0:
        return [[] for _ in range(num_rows_A)]
    num_cols_B = len(B[0])
    #Do the same thing for Matrix B

    # Check if matrices can be multiplied, apply rule for matrix multiplication. Row*Column, if they can't don't return
    # anything.
    if num_cols_A != num_rows_B:
        raise ValueError("Row and Column sections of the matrix you're multiplying must be the same length.")

    # Create a new empty list for our matrix with zeros. This gives us the correct number of columns and rows
    # Because we reference the previous number of columns from B and number of rows from A.
    C = [[0] * num_cols_B for _ in range(num_rows_A)]

    # Our loop finishes us off which finds the dot product for each part of the matrix, row by column.
    # Goes through each row of A
    for i in range(num_rows_A):
        # Goes through each column of B
        for j in range(num_cols_B):
            # Extract the j-th column of B, this tells the program which column it needs to work with.
            # jth is a placeholder, for the first, second, third, etc .... Column. ith is the same for row.
            col_B = [B[k][j] for k in range(num_rows_B)]

            # Multiplies the i-th row of A and the j-th column of B together to get our resultant matrix. And
            #.. We're done.. Finally.
            C[i][j] = dot_prod(A[i], col_B)

    return C