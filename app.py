from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

ROWS = 20
COLS = 20

grid = [[random.choice([0, 1]) for _ in range(COLS)] for _ in range(ROWS)]

def count_neighbors(grid, row, col):
    directions = [
        (-1, -1), (-1, 0), (-1, 1),
        (0, -1),           (0, 1),
        (1, -1),  (1, 0),  (1, 1)
    ]

    count = 0

    for dr, dc in directions:
        r, c = row + dr, col + dc

        if 0 <= r < ROWS and 0 <= c < COLS:
            count += grid[r][c]

    return count

def next_generation(grid):
    new_grid = [[0 for _ in range(COLS)] for _ in range(ROWS)]

    for row in range(ROWS):
        for col in range(COLS):

            neighbors = count_neighbors(grid, row, col)

            if grid[row][col] == 1:
                if neighbors in [2, 3]:
                    new_grid[row][col] = 1
            else:
                if neighbors == 3:
                    new_grid[row][col] = 1

    return new_grid

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/grid')
def get_grid():
    global grid
    grid = next_generation(grid)
    return jsonify(grid)

@app.route('/reset')
def reset():
    global grid
    grid = [[random.choice([0, 1]) for _ in range(COLS)] for _ in range(ROWS)]
    return jsonify({"status": "reset"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
