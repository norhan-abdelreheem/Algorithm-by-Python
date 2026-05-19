import numpy as np

def evaluate_portfolio(weights, mu, Sigma):
     
    ret = np.dot(mu, weights) * 100
    risk = np.sqrt(np.dot(weights.T, np.dot(Sigma, weights))) * 100
    return ret, risk

def initialize_population(pop_size, n_assets):
    
    population = []
    for i in range(pop_size):
        weights = np.array([(i+1)/(pop_size*n_assets)] * n_assets)
        weights[-1] = 1 - sum(weights[:-1])   
        population.append(weights)
    return population

def select_parents(population, Sigma):
    
    risks = [np.sqrt(np.dot(w.T, np.dot(Sigma, w))) for w in population]
    sorted_indices = np.argsort(risks)
    return population[sorted_indices[0]], population[sorted_indices[1]]

def crossover(p1, p2):
   
    child = 0.6*p1 + 0.4*p2  
    return child/np.sum(child)   

def mutate (individual, mutation_strength=0.05):
     
    
    mutation= np.array([mutation_strength, -mutation_strength, 
                         mutation_strength/2, -mutation_strength/2][:len(individual)])
    mutated =np.abs(individual + mutation)
    return mutated/np.sum(mutated)

def optimizePortfolio (mu, Sigma, pop_size=10, generations=20):
    
    n_assets = len(mu)
    pop = initialize_population(pop_size, n_assets)
    best_solutions = []
    
    for gen in range(generations):
         
        p1, p2 = select_parents(pop, Sigma)
        
         
        child = crossover(p1, p2)
        child = mutate(child)
        
        
        risks = [np.sqrt(np.dot(w.T, np.dot(Sigma, w))) for w in pop]
        worst_idx = np.argmax(risks)
        pop[worst_idx] = child
        
         
        best_idx = np.argmin(risks)
        ret, risk = evaluate_portfolio(pop[best_idx], mu, Sigma)
        best_solutions.append((ret, risk))
    
     
    risks = [np.sqrt(np.dot(w.T, np.dot(Sigma, w))) for w in pop]
    returns = [np.dot(mu, w) for w in pop]
    pareto_front = []
    
    for r, s in zip(returns, risks):
        if not any(x[0] >= r and x[1] <= s for x in pareto_front):
            pareto_front = [x for x in pareto_front if not (x[0] <= r and x[1] >= s)]
            pareto_front.append((r*100, s*100))
    
    return sorted(pareto_front, key=lambda x: x[1])

 
mu = np.array([0.12, 0.10, 0.08, 0.05])  
Sigma = np.array([
    [0.10, 0.02, 0.01, 0.00],
    [0.02, 0.08, 0.01, 0.00],
    [0.01, 0.01, 0.05, 0.00],
    [0.00, 0.00, 0.00, 0.02]
])

optimal_portfolios = optimizePortfolio(mu, Sigma)

print("Optimal Portfolios \t Return %\tRisk %\n")
for i, (ret, risk) in enumerate(optimal_portfolios):
    print(f"Portfolio {i+1}\t\tReturn = {ret:.2f}%\tRisk = {risk:.2f}%")