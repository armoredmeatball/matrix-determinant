# Matrix determinant

Minimal Python examples showing the direct formula for a 2×2 matrix and
cofactor expansion for a square matrix.

Run from the repository root:

```sh
uv run python determinant.py
```

Show every calculation step:

```sh
uv run python determinant.py --verbose
```

## Development

Install the locked development dependencies and run the checks:

```sh
uv sync --locked
uv run pytest
uv run ruff check .
```
