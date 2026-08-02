import pytest

from determinant import determinant, determinant_2x2


def test_determinant_2x2() -> None:
    assert determinant_2x2([[3, 8], [4, 6]]) == -14


def test_determinant_3x3() -> None:
    assert determinant([[6, 1, 1], [4, -2, 5], [2, 8, 7]]) == -306


@pytest.mark.parametrize(
    ("matrix", "expected"),
    [
        ([[7]], 7),
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 1),
        ([[2, 4, 2], [2, 4, 2], [1, 0, 3]], 0),
    ],
)
def test_determinant_special_cases(
    matrix: list[list[float]], expected: float
) -> None:
    assert determinant(matrix) == expected
