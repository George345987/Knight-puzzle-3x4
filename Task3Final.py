import tkinter as tk
from tkinter import messagebox
import heapq
import matplotlib.pyplot as plt
from matplotlib.widgets import Button
from collections import deque

# States
INITIAL_STATE = [
    ['B', 'B', 'B'],
    ['.', '.', '.'],
    ['.', '.', '.'],
    ['W', 'W', 'W']
]

TARGET_STATE = [
    ['W', 'W', 'W'],
    ['.', '.', '.'],
    ['.', '.', '.'],
    ['B', 'B', 'B']
]

# Possible knight moves (L-shape)
KNIGHT_MOVES = [
    (-2, -1), (-2, 1), (2, -1), (2, 1),
    (-1, -2), (-1, 2), (1, -2), (1, 2)
]

ROWS = 4
COLS = 3
CELL_SIZE = 80
BOARD_WIDTH = COLS * CELL_SIZE
BOARD_HEIGHT = ROWS * CELL_SIZE
ANIMATION_DELAY = 1000

def is_valid(x, y):
    return 0 <= x < ROWS and 0 <= y < COLS

def get_possible_moves(board):
    moves = []
    for i in range(ROWS):
        for j in range(COLS):
            if board[i][j] != '.':
                for dx, dy in KNIGHT_MOVES:
                    x, y = i + dx, j + dy
                    if is_valid(x, y) and board[x][y] == '.':
                        new_board = [row[:] for row in board]
                        new_board[x][y] = new_board[i][j]
                        new_board[i][j] = '.'
                        moves.append((new_board, (i, j), (x, y)))
    return moves

def heuristic(board):
    misplaced = 0
    for i in range(ROWS):
        for j in range(COLS):
            if board[i][j] != '.' and board[i][j] != TARGET_STATE[i][j]:
                misplaced += 1
    return misplaced

def a_star_search(initial_state):
    visited = set()
    pq = []
    initial_h = heuristic(initial_state)
    heapq.heappush(pq, (initial_h, 0, initial_state, []))

    while pq:
        f, g, current, path = heapq.heappop(pq)
        board_tuple = tuple(tuple(row) for row in current)

        if board_tuple in visited:
            continue
        visited.add(board_tuple)

        if current == TARGET_STATE:
            return path  # Return just the solution path (moves list)

        for new_board, from_pos, to_pos in get_possible_moves(current):
            new_tuple = tuple(tuple(row) for row in new_board)
            if new_tuple in visited:
                continue
            new_path = path + [(new_board, from_pos, to_pos)]  # Store the new board
            h = heuristic(new_board)
            heapq.heappush(pq, (g + 1 + h, g + 1, new_board, new_path))

    return []  # Return empty path if no solution

def draw_board(state, ax):
    ax.clear()
    square_size = 1
    for i in range(4):
        for j in range(3):
            color = 'white' if (i + j) % 2 == 0 else 'lightgray'
            ax.add_patch(
                plt.Rectangle(
                    (j * square_size, (3 - i) * square_size),
                    square_size, square_size,
                    facecolor=color, edgecolor='black', linewidth=2
                )
            )

    for i in range(4):
        for j in range(3):
            piece = state[i][j]
            if piece == 'W':
                ax.text(
                    j + 0.5, 3 - i + 0.5, '♘',
                    fontsize=28, ha='center', va='center', color='blue'
                )
            elif piece == 'B':
                ax.text(
                    j + 0.5, 3 - i + 0.5, '♞',
                    fontsize=28, ha='center', va='center', color='black'
                )

    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlim(0, 3)
    ax.set_ylim(0, 4)
    ax.set_aspect('equal')
    ax.set_frame_on(False)

def animate_solution(solution_path):
    if not solution_path:
        print("No solution found.")
        return

    fig, ax = plt.subplots(figsize=(4, 5))
    plt.subplots_adjust(bottom=0.2)

    current_step = 0

    # Draw the initial state
    draw_board(INITIAL_STATE, ax)

    def next_step(event):
        nonlocal current_step
        if current_step < len(solution_path):
            current_step += 1
            # Retrieve the board state for the current step
            current_board = solution_path[current_step - 1][0]  # Adjust to show the correct board state
            draw_board(current_board, ax)
            plt.draw()

    ax_button = plt.axes([0.4, 0.05, 0.2, 0.075])
    button = Button(ax_button, 'Next Step')
    button.on_clicked(next_step)

    plt.show()

# Find the minimum moves and the solution path
solution_path = a_star_search(INITIAL_STATE)
if solution_path:
    print(f"Minimum moves required: {len(solution_path)}")
    animate_solution(solution_path)
else:
    print("No solution found.")
