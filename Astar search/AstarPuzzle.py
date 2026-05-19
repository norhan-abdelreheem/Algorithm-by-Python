#1.Puzzel solver 

import heapq

class PuzzleSolver:
    def __init__(self, initial_state):
        
        self.initial_state = initial_state
        self.goal_state =(1, 2, 3, 4, 5, 6, 7, 8, 0)   
        self.size = 3   
        self.valid_moves ={0:[1, 3],1:[0, 2, 4],2:[1, 5],3:[0, 4, 6],4:[1, 3, 5, 7],5:[2, 4, 8],6:[3, 7],7:[4, 6, 8],8:[5, 7]}

    def manhattanDistance(self, state):
        distance= 0
        for i in range(len(state)):
            if state[i]== 0:  
                continue
             
            curr_r,curr_col= i // self.size,i% self.size
            
            goal_pos= self.goal_state.index(state[i])
            goal_r, goal_col = goal_pos // self.size, goal_pos % self.size
            distance+= abs(curr_r - goal_r) + abs(curr_col - goal_col)
        return distance

    def getNeighbors(self, state):
        empty_pos =state.index(0)
        neighbors =[]
        for move in self.valid_moves[empty_pos]:
            new_state= self.swap(state, empty_pos, move)
            neighbors.append(new_state)
        return neighbors

    def swap(self, state, i, j):
        new_state= list(state)
        new_state[i], new_state[j] = new_state[j], new_state[i]
        return tuple(new_state)

    def solve(self):
        open_set =[]
        heapq.heappush(open_set,(0 + self.manhattanDistance(self.initial_state), 0, self.initial_state))
        
        came_from = {}
        g_score ={self.initial_state: 0}
        f_score= {self.initial_state: self.manhattanDistance(self.initial_state)}
        
        open_set_hash= {self.initial_state}
        
        while open_set:
            curr_f, curr_g, curr_state = heapq.heappop(open_set)
            open_set_hash.remove(curr_state)
            
            if curr_state == self.goal_state:
                return curr_g
            
            for neighbor in self.getNeighbors(curr_state):
                tentative_g_score = g_score[curr_state] + 1
                
                if neighbor not in g_score or tentative_g_score < g_score[neighbor]:
                    came_from[neighbor] = curr_state
                    g_score[neighbor] = tentative_g_score
                    f_score[neighbor] = tentative_g_score + self.manhattanDistance(neighbor)
                    if neighbor not in open_set_hash:
                        heapq.heappush(open_set, (f_score[neighbor], g_score[neighbor], neighbor))
                        open_set_hash.add(neighbor)
        
        return -1   
 
start = (1, 2, 3, 4, 8, 0, 7, 6, 5)
print("Input board:")
for i in range(0, 9, 3):
    print(start[i:i+3])

sol =PuzzleSolver(start)
steps= sol.solve()
print("Minimum moves to solve:", steps)