ITEMS= [  
    ("Винтовка", "r", 3, 25), ("Пистолет", "p", 2, 15), ("Боекомплект", "a", 2, 15),
    ("Аптечка", "m", 2, 20), ("Ингалятор", "i", 1, 5), ("Нож", "k", 1, 15),
    ("Топор", "x", 3, 20), ("Оберег", "t", 1, 25), ("Фляжка", "f", 1, 15),
    ("Антидот", "d", 1, 10), ("Еда", "s", 2, 20), ("Арбалет", "c", 2, 20),
]
ROWS, COLS, START, MUST = 3, 3, 10, "i"
TOTAL = sum(it[3] for it in ITEMS)  


forced = [it for it in ITEMS if it[1] == MUST]
rest = [it for it in ITEMS if it[1] != MUST]
cap = ROWS * COLS - sum(it[2] for it in forced)
dp = [(0, [])] * (cap + 1) 
for it in rest:
    for j in range(cap, it[2] - 1, -1):
        value, items = dp[j - it[2]]
        if value + it[3] > dp[j][0]:
            dp[j] = (value + it[3], items + [it])
chosen = sorted(forced + dp[cap][1], key=lambda it: -it[2]) 


taken = sum(it[3] for it in chosen)
score = START + taken - (TOTAL - taken)

grid = [[None] * COLS for _ in range(ROWS)]


def place(items):
    free = [(r, c) for r in range(ROWS) for c in range(COLS) if grid[r][c] is None]
    if not items:
        return True
    if not free:
        return False
    r, c = free[0]
    for i, (_, sym, size, _) in enumerate(items):
        for dr, dc in ((0, 1), (1, 0)):  
            cl = [(r + dr * k, c + dc * k) for k in range(size)]
            if all(0 <= a < ROWS and 0 <= b < COLS and grid[a][b] is None for a, b in cl):
                for a, b in cl:
                    grid[a][b] = sym
                if place(items[:i] + items[i + 1:]):
                    return True
                for a, b in cl:
                    grid[a][b] = None
    grid[r][c] = " "  
    if place(items):
        return True
    grid[r][c] = None
    return False


place(chosen)
for row in grid:
    print(",".join(f"[{x or ' '}]" for x in row))
print("\nВзято:", ", ".join(it[0] for it in chosen))
print("Итоговые очки выживания:", score)
print("Счёт положительный" if score > 0 else "Счёт не положительный")