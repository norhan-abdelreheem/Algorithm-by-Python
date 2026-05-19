import heapq

graph = {'A': [('B', 1), ('C', 4)],'B': [('D', 2), ('E', 5)],'C': [('F', 3)],'D': [('G', 1)],'E': [('G', 2)],'F': [('G', 5)],'G': []}

h = {'A': 7, 'B': 6, 'C': 5, 'D': 3, 'E': 2, 'F': 5, 'G': 0}


def A_stSearch(graph, h, start, goal):

    queue = [(0 + h[start], 0, start, [start])]

    visited = set()
    
    while queue:
        f, g, curr, road = heapq.heappop(queue)
        
        if curr == goal:
            return road, g
            
        if curr in visited:
            continue
            
        visited.add(curr)
        
        for nextNode, cost in graph[curr]:

            if nextNode not in visited:

                new_g = g + cost
                new_f = new_g + h[nextNode]
                heapq.heappush(queue, (new_f, new_g,nextNode, road + [nextNode]))
    
    return None, float('inf')


road, cost = A_stSearch(graph, h, 'A', 'G')

print("Best Path:", road)
print("Total Cost:", cost)