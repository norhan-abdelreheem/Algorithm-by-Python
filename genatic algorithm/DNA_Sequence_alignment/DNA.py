


import numpy as np
from itertools import combinations

MATCH_SCORE = 2
MISMATCH_PENALTY = -1
GAP_OPEN_PENALTY = -2
GAP_EXTEND_PENALTY = -0.5


sequences = [
    "GATTACA",
    "GCATGCU",
    "GATTACT"
]

 
def initialize_population(seqs):
    
    population = []
    
    # Example: Align sequences with fixed gap positions
    aligned1 = [
        "G-ATTACA",
        "GCA-TGCU",
        "G-ATTACT"
    ]
    aligned2 = [
        "GATT-ACA",
        "GCATGC-U",
        "GATT-ACT"
    ]
    aligned3 = [
        "G-ATTACA",
        "GCAT-GCU",
        "G-ATTACT"
    ]
    
    population.extend([aligned1, aligned2, aligned3])
    return population

 
def calculate_fitness(alignment):
    
    score = 0
    num_seqs = len(alignment)
    length = len(alignment[0])
    
    for col in range(length):
        column_chars = [alignment[i][col] for i in range(num_seqs)]
        
        # Score matches/mismatches
        for a, b in combinations(column_chars, 2):
            if a == b and a != '-':
                score += MATCH_SCORE
            elif a != b and '-' not in (a, b):
                score += MISMATCH_PENALTY
        
        # Score gaps
        for i in range(num_seqs):
            if alignment[i][col] == '-':
                if col > 0 and alignment[i][col-1] == '-':
                    score += GAP_EXTEND_PENALTY
                else:
                    score += GAP_OPEN_PENALTY
    return score
 
def select_parents(population, fitness):
     
    ranked = sorted(zip(fitness, population), key=lambda x: x[0], reverse=True)
    parent1 = ranked[0][1]
    parent2 = ranked[1][1]
    return parent1, parent2

 
def crossover(parent1, parent2):
     
    midpoint = len(parent1[0]) // 2
    child1 = [
        parent1[i][:midpoint] + parent2[i][midpoint:] for i in range(len(parent1))
    ]
    child2 = [
        parent2[i][:midpoint] + parent1[i][midpoint:] for i in range(len(parent1))
    ]
    return child1, child2

 
def mutate(alignment):
     
    mutated = [list(seq) for seq in alignment]
     
    for seq in mutated:
        seq.insert(2, '-')
    return [''.join(seq) for seq in mutated]

 
def genetic_algorithm(sequences, generations=5):
    population = initialize_population(sequences)
    
    for gen in range(generations):
        print(f"\n   --- Generation {gen + 1} ---\n")
        
        
        fitness = [calculate_fitness(ind) for ind in population]
        for i, (ind, fit) in enumerate(zip(population, fitness)):
            print(f"Alignment {i + 1}\t Score = {fit}\n")
            for seq in ind:
                print(seq)
            print()
        
         
        parent1, parent2 = select_parents(population, fitness)
        
   
        child1, child2 = crossover(parent1, parent2)
        
         
        child2 = mutate(child2)
        
        worst_idx = np.argmin(fitness)
        second_worst_idx = np.argsort(fitness)[1]
        population[worst_idx] = child1
        population[second_worst_idx] = child2
    
     
    best_idx = np.argmax([calculate_fitness(ind) for ind in population])
    return population[best_idx]

 

best_alignment = genetic_algorithm(sequences)
print("\nFinal Best Alignment:\n")
for seq in best_alignment:
    print(seq)