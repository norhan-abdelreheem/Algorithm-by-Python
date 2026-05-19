from copy import deepcopy

 
job_no = 5
mashine_no = 3

jobs = [[(0, 3), (1, 2), (2, 4)],[(1, 4), (2, 1), (0, 3)],
        [(2, 2), (0, 3), (1, 1)],[(0, 5), (2, 2), (1, 3)],
        [(1, 2),(0, 4), (2, 1)]
]

population_size = 6, generation_no = 5, Mutation_Position = [(1,2), (3,4)]   

population = [[0, 1, 2, 3, 4],[4, 3, 2, 1, 0],
              [2, 1, 4, 0, 3],[1, 0, 3, 2, 4],
              [3, 4, 0, 1, 2]
]

def evaluate(individual):
    machine_times = [0] * mashine_no
    job_times = [0] * job_no
    
    for job_idx in individual:
        for machine, duration in jobs[job_idx]:
            start_time = max(job_times[job_idx], machine_times[machine])
            end_time = start_time + duration
            job_times[job_idx] = end_time
            machine_times[machine] = end_time
    
    return max(machine_times)

def curr_generation (population, generation):
     
    fitness = [evaluate(ind) for ind in population]
    print("\nCurrent Population:")
    for i in range(len(population)):
        print(f"Schedule {population[i]} → Makespan: {fitness[i]}")

    # Step 2: Select top 2 individuals
    sorted_population = [x for _, x in sorted(zip(fitness, population))]
    parent1, parent2 = sorted_population[0], sorted_population[1]
    print(f"\nSelected Parents: {parent1}, {parent2}")

    # Step 3: Crossover (Ordered Crossover for permutations)
    def crossover(p1, p2):
        size = len(p1)
        a, b = 1, 3  # Fixed crossover points for deterministic behavior
        child1 = p1[a:b]
        child2 = p2[a:b]
        remaining1 = [x for x in p2 if x not in child1]
        remaining2 = [x for x in p1 if x not in child2]
        return remaining1[:a] + child1 + remaining1[a:], remaining2[:a] + child2 + remaining2[a:]

    offspring1, offspring2 = crossover(parent1, parent2)
    print(f"\nCrossover Result → Offspring: {offspring1}, {offspring2}")

    # Step 4: Mutation (Swap mutation)
    def mutate(individual, gen):
        if gen < len(Mutation_Position):
            a, b = Mutation_Position[gen]
            individual[a], individual[b] = individual[b], individual[a]

    mutate(offspring1, generation)
    mutate(offspring2, generation)
    print(f"After Mutation → Offspring: {offspring1}, {offspring2}")

    # Step 5: Replace worst individuals
    new_population = sorted_population[:-2] + [offspring1, offspring2]
    return new_population

# Main GA loop
best_solution = None
best_fitness = float('inf')

for generation in range(generation_no):
    print(f"\n=== Generation {generation + 1} ===")
    population = curr_generation(population, generation)
    
    # Track best solution
    current_fitness = evaluate(population[0])
    if current_fitness < best_fitness:
        best_fitness = current_fitness
        best_solution = deepcopy(population[0])

# Results
print(f"\nBest schedule found: {best_solution}")
print(f"Makespan: {best_fitness}")

# Print Gantt chart
print("\nGantt Chart:")
machine_times = [0] * mashine_no
job_times = [0] * job_no

print(f"Job no.\t\tMachine no.\tStart\tEnd\tDuration\n")
for job_idx in best_solution:
    for machine, duration in jobs[job_idx]:
        start = max(job_times[job_idx], machine_times[machine])
        end = start + duration
        print(f"Job {job_idx}\t\tMachine {machine}\t{start}\t{end}\t  {duration}")
        job_times[job_idx] = end
        machine_times[machine] = end