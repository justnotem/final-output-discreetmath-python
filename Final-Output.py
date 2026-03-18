import itertools

def generate_truth_table():
    expression = input("Enter logical expression (e.g., (p && q) || !r): ")
    
    # Detect variables (only single letters, avoiding 'and', 'or', 'not')
    variables = sorted(list(set(char for char in expression if char.isalpha())))
    print(f"Variables detected: {', '.join(variables)}")
    
    # Standardize operators for Python
    clean_expr = expression.replace("&&", " and ").replace("||", " or ").replace("!", " not ")
    
    # Header
    print("\nTruth Table")
    header = " ".join(variables) + " | Result"
    print(header)
    print("-" * len(header))

    # Generate combinations
    combinations = list(itertools.product([True, False], repeat=len(variables)))

    for combo in combinations:
        # Create a dictionary mapping: {'p': True, 'q': False, ...}
        values = dict(zip(variables, combo))
        
        try:
            # We pass 'values' as the global context for eval()
            # This handles the variables safely without string replacement!
            result = eval(clean_expr, {"__builtins__": None}, values)
            
            row_str = " ".join(['T' if values[v] else 'F' for v in variables])
            res_str = 'T' if result else 'F'
            print(f"{row_str} | {res_str}")
        except Exception as e:
            print(f"Error evaluating row: {e}")

if __name__ == "__main__":
    generate_truth_table()