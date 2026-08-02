"""Minimal examples of calculating a matrix determinant."""

import argparse


def format_matrix(matrix: list[list[float]], indent: str = "") -> str:
    """Format a matrix as an aligned, square block."""
    cells = [[str(value) for value in row] for row in matrix]
    widths = [max(len(row[column]) for row in cells) for column in range(len(cells[0]))]
    lines = []

    for row_number, row in enumerate(cells):
        if len(cells) == 1:
            left, right = "[", "]"
        elif row_number == 0:
            left, right = "⎡", "⎤"
        elif row_number == len(cells) - 1:
            left, right = "⎣", "⎦"
        else:
            left, right = "⎢", "⎥"

        values = "  ".join(value.rjust(width) for value, width in zip(row, widths))
        lines.append(f"{indent}{left} {values} {right}")

    return "\n".join(lines)


def determinant_2x2(
    matrix: list[list[float]], *, verbose: bool = False, depth: int = 0
) -> float:
    """Return |a b; c d| = ad - bc."""
    (a, b), (c, d) = matrix
    result = a * d - b * c

    if verbose:
        indent = "  " * depth
        print(f"{indent}Determinant of:")
        print(format_matrix(matrix, indent))
        print(f"{indent}= ({a} × {d}) - ({b} × {c}) = {result}")

    return result


def determinant(
    matrix: list[list[float]], *, verbose: bool = False, depth: int = 0
) -> float:
    """Return a square matrix's determinant using cofactor expansion."""
    if len(matrix) == 1:
        return matrix[0][0]
    if len(matrix) == 2:
        return determinant_2x2(matrix, verbose=verbose, depth=depth)

    total = 0.0
    indent = "  " * depth
    if verbose:
        print(f"{indent}Expand the determinant of this matrix along its first row:")
        print(format_matrix(matrix, indent))

    for column, value in enumerate(matrix[0]):
        minor = [row[:column] + row[column + 1 :] for row in matrix[1:]]
        sign = (-1) ** column
        minor_determinant = determinant(minor, verbose=verbose, depth=depth + 1)
        term = sign * value * minor_determinant
        total += term

        if verbose:
            print(
                f"{indent}cofactor {column + 1}: ({sign:+d}) × {value} × "
                f"{minor_determinant} "
                f"(remove row 1, column {column + 1}) = {term}"
            )

    if verbose:
        print(f"{indent}Determinant = {total}")

    return total


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-v", "--verbose", action="store_true", help="show each step")
    args = parser.parse_args()

    matrix_2x2 = [[3, 8], [4, 6]]
    matrix_3x3 = [[6, 1, 1], [4, -2, 5], [2, 8, 7]]

    print("2×2 example:")
    print(f"Result: {determinant_2x2(matrix_2x2, verbose=args.verbose)}")  # -14

    print("\n3×3 example:")
    print(f"Result: {determinant(matrix_3x3, verbose=args.verbose)}")  # -306
