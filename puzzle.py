import heapq
import random

class PuzzleState:
    def __init__(self, board, parent=None, move=None, depth=0):
        self.board = board
        self.parent = parent
        self.move = move
        self.depth = depth

    def __lt__(self, other):
        return (self.depth + manhattan(self.board)) < (other.depth + manhattan(other.board))


def manhattan(board):
    pos = {n: (i // 3, i % 3) for i, n in enumerate(board)}
    dist = 0
    for n in range(1, 9):
        goal_r, goal_c = (n - 1) // 3, (n - 1) % 3
        curr_r, curr_c = pos[n]
        dist += abs(goal_r - curr_r) + abs(goal_c - curr_c)
    return dist


def neighbors(state):
    b = state.board
    i = b.index(0)
    row, col = divmod(i, 3)
    results = []
    for dr, dc, action in [(-1, 0, 'Up'), (1, 0, 'Down'), (0, -1, 'Left'), (0, 1, 'Right')]:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            j = r * 3 + c
            new_board = list(b)
            new_board[i], new_board[j] = new_board[j], new_board[i]
            results.append(PuzzleState(tuple(new_board), state, action, state.depth + 1))
    return results


def reconstruct_path(state):
    path, states = [], []
    while state.parent is not None:
        path.append(state.move)
        states.append(state.board)
        state = state.parent
    states.append(state.board)
    path.reverse()
    states.reverse()
    return path, states


def print_board(board):
    for i in range(0, 9, 3):
        print(" ".join(str(x) if x != 0 else "_" for x in board[i:i + 3]))
    print()


def a_star(start_board, goal_board):
    start = PuzzleState(start_board)
    open_heap = []
    heapq.heappush(open_heap, (manhattan(start.board), start))
    closed = set()

    while open_heap:
        _, current = heapq.heappop(open_heap)

        if current.board == goal_board:
            return reconstruct_path(current)

        closed.add(current.board)

        for neighbor in neighbors(current):
            if neighbor.board in closed:
                continue
            f_score = neighbor.depth + manhattan(neighbor.board)
            heapq.heappush(open_heap, (f_score, neighbor))

    return None, None


def generate_random_board():
    board = list(range(9))
    while True:
        random.shuffle(board)
        if is_solvable(board):
            return tuple(board)


def is_solvable(board):
    inv_count = 0
    for i in range(8):
        for j in range(i + 1, 9):
            if board[i] and board[j] and board[i] > board[j]:
                inv_count += 1
    return inv_count % 2 == 0


def get_manual_board():
    print("Enter your board configuration (digits 0–8, where 0 = blank):")
    while True:
        try:
            values = list(map(int, input("Enter 9 numbers separated by space: ").split()))
            if sorted(values) != list(range(9)):
                print("❌ Invalid entry. Please include all numbers 0–8 exactly once.")
                continue
            if not is_solvable(values):
                print("⚠️ That board is unsolvable. Please enter a solvable configuration.")
                continue
            return tuple(values)
        except ValueError:
            print("❌ Invalid input. Use only numbers separated by spaces.")


def player_move(board):
    i = board.index(0)
    row, col = divmod(i, 3)
    move = input("Enter move (Up/Down/Left/Right) or type 'quit'/'solve': ").strip().capitalize()

    if move == "Quit":
        print("👋 Thanks for playing!")
        exit()
    elif move == "Solve":
        return "solve"

    move_map = {'Up': (-1, 0), 'Down': (1, 0), 'Left': (0, -1), 'Right': (0, 1)}

    if move not in move_map:
        print("❌ Invalid move. Try again.")
        return board

    dr, dc = move_map[move]
    r, c = row + dr, col + dc
    if not (0 <= r < 3 and 0 <= c < 3):
        print("🚫 Can't move that way.")
        return board

    j = r * 3 + c
    new_board = list(board)
    new_board[i], new_board[j] = new_board[j], new_board[i]
    return tuple(new_board)


def play_game():
    print("Welcome to the 8-Puzzle Game 🧩")
    choice = input("Do you want to (1) Enter numbers manually or (2) Generate randomly? ").strip()

    if choice == "1":
        start_board = get_manual_board()
    else:
        start_board = generate_random_board()

    goal_board = (1, 2, 3, 4, 5, 6, 7, 8, 0)
    print("\nStarting Board:")
    print_board(start_board)

    while True:
        print("Options:")
        print(" - Play manually (enter Up/Down/Left/Right)")
        print(" - Type 'solve' anytime for instant solution")
        print(" - Type 'quit' anytime to exit\n")

        move = player_move(start_board)
        if move == "solve":
            moves, states = a_star(start_board, goal_board)
            if moves:
                print(f"✅ Solved in {len(moves)} moves:")
                for i, (mv, st) in enumerate(zip(moves, states[1:]), start=1):
                    print(f"Move {i}: {mv}")
                    print_board(st)
                print("🎉 Puzzle solved instantly!")
            else:
                print("❌ No solution found.")
            break
        elif isinstance(move, tuple):
            start_board = move
            print_board(start_board)
            if start_board == goal_board:
                print("🎉 You solved it manually! Well done!")
                break


if __name__ == "__main__":
    play_game()
