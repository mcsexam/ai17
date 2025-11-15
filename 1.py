def f(x):
    return -(x - 3)**2 + 10

def hill_climbing(start, step=0.1, max_iter=1000):
    current = start
    for _ in range(max_iter):
        neighbors = [current - step, current + step]
        next_move = max(neighbors, key=f)
        if f(next_move) <= f(current):
            break
        current = next_move
    return current, f(current)

if __name__ == "__main__":
    max_x, max_val = hill_climbing(start=0)
    print(f"Maximum at x = {max_x:.6g}, f(x) = {max_val:.6g}")
