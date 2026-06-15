"""Reference implementation for Grids and Spatial Search."""

from math import dist, floor


def nearest_linear(points, query):
    if not points:
        return None
    return min(points, key=lambda point: dist(point, query))


def grid_cell(point, cell_size):
    return (floor(point[0] / cell_size), floor(point[1] / cell_size))


def build_grid(points, cell_size):
    grid = {}
    for point in points:
        grid.setdefault(grid_cell(point, cell_size), []).append(point)
    return grid


def nearest_grid(grid, cell_size, query):
    if not grid:
        return None
    q_cell = grid_cell(query, cell_size)
    best_point = None
    best_dist = float("inf")
    
    if q_cell in grid:
        for pt in grid[q_cell]:
            d = dist(pt, query)
            if d < best_dist:
                best_dist = d
                best_point = pt
                
    for cell, pts in grid.items():
        cx, cy = cell
        cell_x_min = cx * cell_size
        cell_x_max = (cx + 1) * cell_size
        cell_y_min = cy * cell_size
        cell_y_max = (cy + 1) * cell_size
        
        closest_x = max(cell_x_min, min(query[0], cell_x_max))
        closest_y = max(cell_y_min, min(query[1], cell_y_max))
        min_cell_dist = dist((closest_x, closest_y), query)
        
        if min_cell_dist < best_dist:
            for pt in pts:
                d = dist(pt, query)
                if d < best_dist:
                    best_dist = d
                    best_point = pt
    return best_point
