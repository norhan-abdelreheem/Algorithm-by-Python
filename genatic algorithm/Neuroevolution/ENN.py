import numpy as np

class SimpleNet:
    def __init__(self, weight1, weight2):
        self.weight1 = weight1
        self.weight2 = weight2
    
    def predict(self, x):
        hidden = np.tanh(self.weight1 * x)
        return self.weight2 * hidden

def evaluate_network(network):
    test_inputs = [-1.0, -0.5, 0.0, 0.5, 1.0]
    correct_outputs = [x**2 for x in test_inputs]
    network_guesses = [network.predict(x) for x in test_inputs]
    errors = [(guess - correct)**2 for guess, correct in zip(network_guesses, correct_outputs)]
    return np.mean(errors)

 
population = [
    SimpleNet(0.1, 0.1),
    SimpleNet(0.2, 0.2),
    SimpleNet(0.3, 0.3),
    SimpleNet(0.4, 0.4)
]

MUTATION_STRENGTH = 0.1

for generation in range(5):
    print(f"\n=== Generation {generation + 1} ===")
    
     
    scored_nets = [(evaluate_network(net), net) for net in population]
    
    
    scored_nets.sort(key=lambda x: x[0])
    
     
    for i, (score, net) in enumerate(scored_nets):
        print(f"Network {chr(65+i)}: w1={net.weight1:.1f}, w2={net.weight2:.1f} | Error: {score:.4f}")

    
    parent1 = scored_nets[0][1]
    parent2 = scored_nets[1][1]
    print(f"\nBest parents:")
    print(f"Parent 1: w1={parent1.weight1:.1f}, w2={parent1.weight2:.1f}")
    print(f"Parent 2: w1={parent2.weight1:.1f}, w2={parent2.weight2:.1f}")

     
    child1 = SimpleNet(parent1.weight1, parent2.weight2)
    child2 = SimpleNet(parent2.weight1, parent1.weight2)
    print(f"\nChildren before mutation:")
    print(f"Child 1: w1={child1.weight1:.1f}, w2={child1.weight2:.1f}")
    print(f"Child 2: w1={child2.weight1:.1f}, w2={child2.weight2:.1f}")

     
    child2.weight1 += MUTATION_STRENGTH
    print(f"\nAfter mutating Child 2:")
    print(f"Child 2: w1={child2.weight1:.1f}, w2={child2.weight2:.1f}")

     
    population = [scored_nets[0][1], scored_nets[1][1], child1, child2]