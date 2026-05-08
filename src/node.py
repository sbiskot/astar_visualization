import pygame

from constants import WHITE, BLACK


class Node:
    def __init__(self, row: int, column: int, width: int, total_rows: int):
        self.color = WHITE
        self.total_rows = total_rows
        self.width = width
        self.column = column
        self.row = row
        self.x = row * width
        self.y = column * width
        self.neighbors: list = []

    def draw(self, display: pygame.surface.Surface) -> None:
        pygame.draw.rect(display, self.color, (self.x, self.y, self.width - 1, self.width - 1))

    def get_pos(self) -> tuple[int, int]:
        return self.x, self.y

    def is_barrier(self) -> bool:
        return self.color == BLACK

    def update_neighbors(self, grid) -> None:
        self.neighbors = []
        
        # UP
        if self.row > 0 and not grid[self.row - 1][self.column].is_barrier():
            self.neighbors.append(grid[self.row - 1][self.column])

        # DOWN
        if self.row < self.total_rows - 1 and not grid[self.row + 1][self.column].is_barrier():
            self.neighbors.append(grid[self.row + 1][self.column])

        # LEFT
        if self.column > 0 and not grid[self.row][self.column - 1].is_barrier():
            self.neighbors.append(grid[self.row][self.column - 1])

        # RIGHT
        if self.column < self.total_rows - 1 and not grid[self.row][self.column + 1].is_barrier():
            self.neighbors.append(grid[self.row][self.column + 1])

    def __lt__(self, other):
        return False
