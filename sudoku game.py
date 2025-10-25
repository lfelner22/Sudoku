# -*- coding: utf-8 -*-
"""
Created on Wed Oct 15 09:57:11 2025

@author: felnel
"""


import random

#creates the board without any numbers
def make_empty_board():
    return [["." for _ in range(9)] for _ in range(9)]

#checks if the number is valid based off the row column and the square it's in
def is_valid(board, row, col, num):
    num = str(num)
    for i in range(9):
        if board[row][i] == num or board[i][col] == num:
            return False
    start_row = (row // 3) * 3
    start_col = (col // 3) * 3
    for i in range(3):
        for j in range(3):
            if board[start_row + i][start_col + j] == num:
                return False
    return True
#Solves the Sudoku board using backtracking
def solve_board(board):
    for row in range(9):
        for col in range(9):
            if board[row][col] == ".":
                for num in range(1, 10):
                    if is_valid(board, row, col, num):
                        board[row][col] = str(num)
                        if solve_board(board):
                            return True
                        board[row][col] = "."
                return False
    return True
#Generates a fully filled, valid Sudoku board
def generate_full_board():
    board = make_empty_board()
    solve_board(board)
    return board
#Removes numbers from the board to create a playable puzzle
def make_puzzle(board, holes=40):
    puzzle = [row[:] for row in board]
    cells = [(r, c) for r in range(9) for c in range(9)]
    random.shuffle(cells)
    count = 0
    while count < holes and cells:
        r, c = cells.pop()
        backup = puzzle[r][c]
        puzzle[r][c] = "."
        copy = [row[:] for row in puzzle]
        if solve_board(copy):
            count += 1
        else:
            puzzle[r][c] = backup
    return puzzle
#Checks if the board is completely filled (no empty cells)
def board_done(board):
    return all(cell != "." for row in board for cell in row)
#Prints the Sudoku board in a clean, formatted layout
def make_board(board):  
    p = ""
    for l in range(9):
        p += "|"
        for i in range(9):
            p += f" {board[l][i]}"
            if i in [2, 5, 8]:
                p += " |"
        p += "\n"
        if l in [2, 5, 8]:
            p += "-------------------------\n"
    print("-------------------------")
    print(p)
#Runs the full interactive Sudoku game loop in the terminal
def play_game():
    full_board = generate_full_board()
    puzzle = make_puzzle(full_board, holes=40)
    while not board_done(puzzle):
        make_board(puzzle)
        try:
            row = int(input("Give row (0–8): "))
            col = int(input("Give column (0–8): "))
            num = int(input("Give number (1–9): "))
        except ValueError:
            print("Invalid input. Try again.")
            continue
        if not (0 <= row < 9 and 0 <= col < 9 and 1 <= num <= 9):
            print("Out of range. Try again.")
            continue
        if puzzle[row][col] != ".":
            print("Cell already filled. Try another.")
            continue
        if is_valid(puzzle, row, col, num):
            puzzle[row][col] = str(num)
        else:
            print("Invalid move.")
    print("Congratulations! You've completed the puzzle.")
    make_board(puzzle)

play_game()
