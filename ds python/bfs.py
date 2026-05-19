import collections

def input_grid():
    
    while True:
        try:
            m = int(input("Enter the number of rows (m): "))
            n = int(input("Enter the number of columns (n): "))
            if 1 <= m <= 40 and 1 <= n <= 40:
                break
            else:
                print("Error: m and n must be between 1 and 40.")
        except ValueError:
            print("Error: Please enter valid integers for m and n.")

    # Input grid values
    grid = []
    for i in range(m):
        while True:
            row_input = input(f"Enter row {i+1} (space-separated 0s and 1s): ").strip()
            row = []
            valid = True
            for num in row_input.split():
                if num not in ['0', '1']:
                    valid = False
                    break
                row.append(int(num))
            if valid and len(row) == n:
                grid.append(row)
                break
            else:
                print(f"Error: Row must contain exactly {n} integers (0s and 1s).")

     
    while True:
        try:
            k = int(input("Enter the maximum number of obstacles to eliminate (k): "))
            if 0 <= k <= m * n:
                break
            else:
                print(f"Error: k must be between 0 and {m * n}.")
        except ValueError :
            print("Error: Please enter a valid integer for k.")

    return grid, k

class game:

   grid:list[list[int]] #2d list 
   k=0

    

   def shortest_path(self,grid: list[list[int]], k: int)->int:
      
       m=len(grid) 
       n=len(grid[0])
       if m == 1 and n == 1:   #check if grid empty
            print("Grid is empty")
            return 0
       dirctions = ((0, 1), (1, 0), (0, -1), (-1, 0))
       q = collections.deque([(0, 0, k)])
       visited = set()
       visited.add((0, 0, k))

       step = 0
       while q:
            step += 1
            for _ in range(len(q)):
                i, j, eliminate = q.popleft()
                for dx, dy in dirctions:
                    x = i + dx           
                    y = j + dy
                    if 0 <= x < m and 0 <= y < n:
                        if x == m - 1 and y == n - 1:
                            return step
                        new_eliminate = eliminate - grid[x][y]
                        if new_eliminate >= 0 and (x, y, new_eliminate) not in visited:
                            visited.add((x, y, new_eliminate))
                            q.append((x, y, new_eliminate))
       return -1

# Main execution
if __name__ == "__main__":
    grid, k = input_grid()
    solution = game()
    length = game.shortest_path(grid, k)
    print(f"The length of the shortest path is: ",length)
