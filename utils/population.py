import random
import numpy as np


class Population:
    def __init__(self, pop_size, problem_size):
        self.pop = []
        self.pop_size = pop_size
        self.problem_size = problem_size

    def create_population(self):
        self.pop = []
        for _ in range(self.pop_size):
            population = np.zeros(self.problem_size)

            indices = np.random.choice(self.problem_size, size=10, replace=False)

            weights = np.random.uniform(0.01, 1, size=10)
            normal_weights = weights / sum(weights)

            for i, index in enumerate(indices):
                population[index] = normal_weights[i]

            self.pop.append(population.tolist())
