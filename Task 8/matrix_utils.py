from typing import List


def matrix_multiply(matrix1: List[List[int]], matrix2: List[List[int]]) -> List[List[int]]:
    """
    Множення двох матриць.

    >>> matrix_multiply([[1, 2], [3, 4]], [[5, 6], [7, 8]])
    [[19, 22], [43, 50]]
    >>> matrix_multiply([[2, 0], [1, 2]], [[1, 2], [3, 4]])
    [[2, 4], [7, 10]]
    >>> matrix_multiply([[1, 2, 3]], [[4], [5], [6]])
    [[32]]
    >>> matrix_multiply([[1, 2]], [[3, 4], [5, 6]])
    [[13, 16]]
    """
    if not matrix1 or not matrix2 or len(matrix1[0]) != len(matrix2):
        raise ValueError("Incompatible matrix sizes for multiplication")
    result = []
    for row in matrix1:
        new_row = []
        for col in zip(*matrix2):
            new_row.append(sum(a * b for a, b in zip(row, col)))
        result.append(new_row)
    return result


def transpose_matrix(matrix: List[List[int]]) -> List[List[int]]:
    """
    Транспонує матрицю.

    >>> transpose_matrix([[1, 2], [3, 4]])
    [[1, 3], [2, 4]]
    >>> transpose_matrix([[1, 2, 3]])
    [[1], [2], [3]]
    >>> transpose_matrix([[1], [2], [3]])
    [[1, 2, 3]]
    >>> transpose_matrix([])
    []
    >>> transpose_matrix([[1]])
    [[1]]
    """
    if not matrix:
        return []
    return [list(row) for row in zip(*matrix)]
