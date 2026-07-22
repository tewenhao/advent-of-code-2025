import re

def parse_input(text):
    press_num = re.search(r"\{(.*?)\}", text).group(1).strip().split(',')
    num_buttons = len(press_num)
    result_vector = list(map(lambda x: int(x), press_num))
    button_strings = re.findall(r"\((.*?)\)", text)

    button_matrix = []
    for string in button_strings:
        buttons = map(lambda x: int(x), string.split(','))
        row = [0 for _ in range(num_buttons)]
        for button in buttons:
            row[button] = 1
        button_matrix.append(row)

    # Pure Python Transpose: converts rows=buttons to columns=buttons
    # A will be an M x N matrix (M rows = indicators, N columns = buttons)
    A = [list(x) for x in zip(*button_matrix)]
    b = [float(x) for x in result_vector]
    
    return A, b

def pure_python_ilp_solver(A, b):
    M = len(A)
    N = len(A[0])
    
    # Create the augmented matrix [A | b]
    aug = [A[r] + [b[r]] for r in range(M)]
    
    # 1. Gauss-Jordan Elimination
    pivot_row = 0
    pivots = [] # Stores (row, col)
    
    for col in range(N):
        if pivot_row >= M:
            break
            
        # Find the best pivot row in the current column (partial pivoting)
        best_row = pivot_row
        for r in range(pivot_row + 1, M):
            if abs(aug[r][col]) > abs(aug[best_row][col]):
                best_row = r
                
        if abs(aug[best_row][col]) < 1e-9:
            continue # Free variable column, skip it
            
        # Swap rows
        aug[pivot_row], aug[best_row] = aug[best_row], aug[pivot_row]
        pivots.append((pivot_row, col))
        
        # Normalize the pivot row
        pivot_val = aug[pivot_row][col]
        aug[pivot_row] = [x / pivot_val for x in aug[pivot_row]]
        
        # Eliminate this column from all other rows
        for r in range(M):
            if r != pivot_row:
                factor = aug[r][col]
                aug[r] = [aug[r][c] - factor * aug[pivot_row][c] for c in range(N + 1)]
                
        pivot_row += 1

    # Extract dependent and free variable columns
    pivot_cols = [c for r, c in pivots]
    free_cols = [c for c in range(N) if c not in pivot_cols]
    
    # 2. Map equations: x_pivot = base_val + sum(-coeff * x_free)
    dependent_formulas = {}
    for r, c in pivots:
        base_val = aug[r][-1]
        coeffs = {fc: -aug[r][fc] for fc in free_cols}
        dependent_formulas[c] = (base_val, coeffs)

    min_sum = float('inf')
    best_x = None
    
    # 3. Recursive DFS bounding search over the free variables
    def search_free_vars(free_idx, current_free_vals):
        nonlocal min_sum, best_x
        
        if free_idx == len(free_cols):
            # Evaluate all dependent variables using current free choices
            x = [0] * N
            for fc, val in current_free_vals.items():
                x[fc] = val
                
            for pc, (base_val, coeffs) in dependent_formulas.items():
                calc_val = base_val + sum(coeffs[fc] * current_free_vals[fc] for fc in free_cols)
                rounded = int(round(calc_val))
                
                # Check for integer precision and non-negativity constraints
                if abs(calc_val - rounded) > 1e-4 or rounded < 0:
                    return # Invalid branch
                x[pc] = rounded
                
            total_presses = sum(x)
            if total_presses < min_sum:
                min_sum = total_presses
                best_x = x
            return

        fc = free_cols[free_idx]
        # For Advent of Code, free variable sizes are typically small (0 to 50)
        # Adjust upper bound if your input has massive single-button press loops
        for val in range(0, 200): 
            current_free_vals[fc] = val
            search_free_vars(free_idx + 1, current_free_vals)
            del current_free_vals[fc]

    search_free_vars(0, {})
    return min_sum, best_x

# Main Loop
with open("day10/day10input.txt", 'r') as file:
    total = 0.0

    for line in file:
        if not line.strip(): 
            continue
        A, b = parse_input(line)
        min_presses, solution_vector = pure_python_ilp_solver(A, b)
        print(f"Minimum Sum of Elements: {min_presses}")
        print(f"Button Press Vector: {solution_vector}\n")

        total += min_presses

    print(total)
