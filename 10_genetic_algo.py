!pip install pygad

# Import required libraries
import pygad
import numpy as np

# Target string
TARGET = "Darshana"
TARGET_ASCII = np.array([ord(ch) for ch in TARGET])
print("Target ASCII Values:", TARGET_ASCII)

# Fitness function
def fitness_func(ga_instance, solution, solution_idx):
    solution_int = np.round(solution).astype(int)
    return np.sum(solution_int == TARGET_ASCII)

# Gene space: ASCII values for A–Z
gene_space = list(range(68, 116))

# Create Genetic Algorithm instance
ga = pygad.GA(
    num_generations=500,         # number of generations
    sol_per_pop=50,              # population size
    num_parents_mating=25,       # parents selected for mating
    num_genes=len(TARGET_ASCII), # number of genes
    gene_space=gene_space,       # possible values for each gene
    fitness_func=fitness_func,   # fitness function
    crossover_type="single_point",
    mutation_percent_genes=20,   # mutation rate
    keep_elitism=5               # keep top 5 solutions
)

print("GA Model Created Successfully!")

# Run the genetic algorithm
ga.run()
print("Training Completed!")

# Extract the best solution
best_solution, best_fitness, _ = ga.best_solution()

# Convert ASCII values back to characters
final_string = ''.join([chr(int(round(g))) for g in best_solution])

print("Final Output:", final_string)
print("Fitness Score:", best_fitness)
