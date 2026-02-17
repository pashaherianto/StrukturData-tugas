import time

# board size and initial configuration
_board = (
    (0, 0, 0, 0, 0),
    (0, 1, 1, 1, 0),
    (0, 0, 1, 0, 0),
    (0, 0, 0, 0, 0),
    (0, 0, 0, 0, 0),
)

SYMBOL_ALIVE = '■'
SYMBOL_DEAD = '.'


def render(bd):
    # bangun setiap baris sebagai string dengan spasi antara sel
    for row in bd:
        print(' '.join(SYMBOL_ALIVE if c == 1 else SYMBOL_DEAD for c in row))
    print()


def neighbor_count(bd, r, c):
    rows = len(bd)
    cols = len(bd[0])
    # hitung semua tetangga dengan comprehension
    return sum(
        bd[r + dr][c + dc]
        for dr in (-1, 0, 1)
        for dc in (-1, 0, 1)
        if not (dr == 0 and dc == 0)
        and 0 <= r + dr < rows
        and 0 <= c + dc < cols
    )


def step(bd):
    rows = len(bd)
    cols = len(bd[0])
    new = [ [0]*cols for _ in range(rows) ]
    for r in range(rows):
        for c in range(cols):
            n = neighbor_count(bd, r, c)
            if bd[r][c] == 1:
                new[r][c] = 1 if (2 <= n <= 3) else 0
            else:
                new[r][c] = 1 if n == 3 else 0
    return new


if __name__ == '__main__':
    grid = [list(row) for row in _board]
    for gen in range(5):
        print('Generasi:', gen)
        render(grid)
        grid = step(grid)
        time.sleep(1)
