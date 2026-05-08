import pygame

from queue import PriorityQueue

from constants import WHITE, GREY, PINK, GREEN, RED, BLACK, FRAMERATE, WIDTH, HEIGHT, GRID_WIDTH, GRID_ROWS
from node import Node

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('A* Pathfinding Algorithm')
clock = pygame.time.Clock()


def h_distance(pos1: tuple[int, int], pos2: tuple[int, int]) -> int:
    x1, y1 = pos1
    x2, y2 = pos2
    return abs(x1 - x2) + abs(y1 - y2)


def make_grid(rows: int, grid_width: int) -> list[list[Node]]:
    grid = []
    node_width = grid_width // rows

    for row in range(rows):
        grid.append([])
        for col in range(rows):
            node = Node(row, col, node_width, rows)
            grid[row].append(node)

    return grid


def draw_grid(grid: list[list[Node]]) -> None:
    for row in grid:
        for node in row:
            node.draw(screen)

    pygame.display.update()


def get_clicked_node(mouse_pos: tuple[int, int], rows: int, grid_width: int) -> tuple[int, int]:
    node_width = grid_width // rows
    x = max(0, min(mouse_pos[0], grid_width-1))
    y = max(0, min(mouse_pos[1], HEIGHT-10))
            
    row = x // node_width
    column = y // node_width

    return row, column


def set_start_end_barrier_node(grid: list[list[Node]], start_node: Node, end_node: Node) -> tuple[Node, Node]:
    row, column = get_clicked_node(pygame.mouse.get_pos(), GRID_ROWS, GRID_WIDTH)
    node = grid[row][column]

    if not start_node and node != end_node:
        start_node = node
        start_node.color = GREEN
    elif not end_node and node != start_node:
        end_node = node
        end_node.color = RED
    elif end_node != node != start_node:
        node.color = BLACK

    return start_node, end_node


def reset_node_color(grid: list[list[Node]], start_node: Node, end_node: Node) -> tuple[Node, Node]:
    row, column = get_clicked_node(pygame.mouse.get_pos(), GRID_ROWS, GRID_WIDTH)
    node = grid[row][column]
    node.color = WHITE

    if node == end_node:
        end_node = None
    elif node == start_node:
        start_node = None

    return start_node, end_node


def reconstruct_path(grid: list[list[Node]], came_from: dict[Node], current_node: Node, start_node: Node) -> None:
    while current_node != start_node:
        current_node = came_from[current_node]
        current_node.color = PINK

    start_node.color = GREEN
    draw_grid(grid)


def a_star_algorithm(grid: list[list[Node]], start_node: Node, end_node: Node) -> bool:
    open_set: set[Node] = {start_node}
    came_from: dict[Node] = {}
    queue = PriorityQueue()

    g_score = {node: 200 for row in grid for node in row}
    g_score[start_node] = 0
    f_score = {node: 200 for row in grid for node in row}
    f_score[start_node] = h_distance(start_node.get_pos(), end_node.get_pos())

    queue.put((f_score[start_node], start_node))

    while not queue.empty():
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        current_node = queue.get()[1]
        open_set.remove(current_node)

        if current_node == end_node:
            reconstruct_path(grid, came_from, current_node, start_node)
            current_node.color = RED
            return True

        for neighbor in current_node.neighbors:
            temp_g_score = g_score[current_node] + 1

            if temp_g_score < g_score[neighbor]:
                came_from[neighbor] = current_node
                g_score[neighbor] = temp_g_score
                f_score[neighbor] = temp_g_score + h_distance(current_node.get_pos(), end_node.get_pos())

                if neighbor not in open_set:
                    queue.put((f_score[neighbor], neighbor))
                    open_set.add(neighbor)
                    neighbor.color = GREY

        if current_node != start_node:
            current_node.color = GREY
        draw_grid(grid)

    return False

def clear_grid(grid: list[list[Node]]) -> None:
    for row in grid:
        for node in row:
            if node.color == GREY or node.color == PINK:
                node.color = WHITE
    
def main() -> None:
    grid = make_grid(GRID_ROWS, GRID_WIDTH)
    running = True
    start_node: Node = None
    end_node: Node = None

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    grid = make_grid(GRID_ROWS, GRID_WIDTH)
                    start_node = None
                    end_node = None

                if event.key == pygame.K_SPACE and start_node and end_node:
                    clear_grid(grid)
                    for row in grid:
                        for node in row:
                            node.update_neighbors(grid)

                    a_star_algorithm(grid, start_node, end_node)

        if pygame.mouse.get_pressed()[0]:  # LEFT CLICK
            start_node, end_node = set_start_end_barrier_node(grid, start_node, end_node)
        elif pygame.mouse.get_pressed()[2]:  # RIGHT CLICK
            start_node, end_node = reset_node_color(grid, start_node, end_node)

        draw_grid(grid)
        clock.tick(FRAMERATE)

    pygame.quit()


if __name__ == '__main__':
    main()
