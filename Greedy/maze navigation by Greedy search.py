#A.maze navigation

import heapq

game = [
    ['S', '0', '1', '0', 'G'],
    ['1', '0', '1', '0', '1'],
    ['1', '0', '0', '0', '1']
]
di = [(-1, 0), (1, 0), (0, -1), (0, 1)]  

 
for i in range(len(game)):
    for j in range(len(game[0])):
        if game[i][j] == 'S':
            start = (i, j)   
        elif game[i][j] == 'G':
            goal = (i, j)

 
def h(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

rows = len(game)
columns = len(game[0])

def greedy_search(maze, start, goal):
    visited = set()
    path = {}
    priority_queue = []
    heapq.heappush(priority_queue, (h(start, goal), start))
    visited.add(start)  
    
    while priority_queue:
        _, current = heapq.heappop(priority_queue)   
        
        if current == goal:
            break
            
        for dx, dy in di:
            nx = current[0] + dx
            ny = current[1] + dy
            next_node = (nx, ny)   
            
             
            if (0 <= nx < rows and 0 <= ny < columns and 
                maze[nx][ny] != '1' and 
                next_node not in visited):
                
                visited.add(next_node)
                path[next_node] = current   
                heapq.heappush(priority_queue, (h(next_node, goal), next_node))
     
    if goal in path:
        final_path = []
        current = goal
        while current != start:
            final_path.append(current)
            current = path[current]
        final_path.append(start)
        final_path.reverse()
        return final_path
    else:
        return None   

path = greedy_search(game, start, goal)
print("Path from S to G using Greedy Search:")
if path:
    for step in path:
        print(step)
else:
    print("No path found")