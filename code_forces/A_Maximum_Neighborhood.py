import sys

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
        
    t = int(input_data[0])
    
    for i in range(1, t + 1):
        n = int(input_data[i])
        
        if n == 1:
            print(1)
            continue
            
        max_cost = 0
        
        for r in range(1, n + 1):
            for c in range(1, n + 1):
                val = (r - 1) * n + c
                current_cost = val
                
                if r > 1:
                    current_cost += val - n  # Up
                if r < n:
                    current_cost += val + n  # Down
                if c > 1:
                    current_cost += val - 1  # Left
                if c < n:
                    current_cost += val + 1  # Right
                
                if current_cost > max_cost:
                    max_cost = current_cost
                    
        print(max_cost)

if __name__ == '__main__':
    solve()