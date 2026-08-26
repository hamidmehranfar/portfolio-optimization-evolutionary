import random


class DifferentialMutation:
    def __init__(self, F) -> None:
        self.F = F
        self.lower_bound = 0
        self.upper_bound = 1

    def mutation(self, population, index):
        pop_indices = [i for i in range(len(population)) if i != index]
        sampled_indices = random.sample(pop_indices, k=3)

        mutated_child = [
            population[sampled_indices[0]][i]
            + self.F
            * (population[sampled_indices[1]][i] - population[sampled_indices[2]][i])
            for i in range(len(population[index]))
        ]

        for j in range(len(mutated_child)):
            if mutated_child[j] < self.lower_bound:
                mutated_child[j] = self.lower_bound
            if mutated_child[j] > self.upper_bound:
                mutated_child[j] = self.upper_bound

        return mutated_child
