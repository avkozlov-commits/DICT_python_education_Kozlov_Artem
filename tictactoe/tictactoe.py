def print_board(grid):
    print("---------")
    for row in grid:
        print(f"| {' '.join(row)} |")
    print("---------")

def check_status(grid):
    flat = "".join("".join(row) for row in grid)
    lines = [
        flat[0:3], flat[3:6], flat[6:9],
        flat[0::3], flat[1::3], flat[2::3],
        flat[0::4], flat[2:7:2]
    ]
    if "XXX" in lines:
        return "X wins"
    if "OOO" in lines:
        return "O wins"
    if " " not in flat:
        return "Draw"
    return None

grid = [[" ", " ", " "] for _ in range(3)]
print_board(grid)
turn = "X"

while True:
    coords = input("Enter the coordinates: ").split()
    if len(coords) != 2 or not (coords[0].isdigit() and coords[1].isdigit()):
        print("You should enter numbers!")
        continue
    r, c = int(coords[0]), int(coords[1])
    if not (1 <= r <= 3 and 1 <= c <= 3):
        print("Coordinates should be from 1 to 3!")
        continue
    if grid[r - 1][c - 1] != " ":
        print("This cell is occupied! Choose another one!")
        continue

    grid[r - 1][c - 1] = turn
    print_board(grid)

    result = check_status(grid)
    if result:
        print(result)
        break

    turn = "O" if turn == "X" else "X"
