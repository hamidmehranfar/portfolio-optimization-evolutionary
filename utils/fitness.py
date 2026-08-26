import numpy as np
from utils.data import Data
from statistics import mean, stdev
import random


class Fitness:
    def __init__(
        self,
        data: Data,
        problem_size,
        pop_size,
    ):
        self.data = data
        self.problem_size = problem_size
        self.pop_size = pop_size

    def fitness(self, individual):
        r_differents = []

        for market in self.data.markets:
            calculated_profit = 0
            for i, profit in enumerate(market.stocks):
                calculated_profit += profit * individual[i]
            r_differents.append(calculated_profit - market.Rf)

        return mean(r_differents) / stdev(r_differents)

    def normalize_data(self, individual):
        total = sum(individual)
        return [val / total for val in individual]

    def repair(self, individual):
        non_zeros_values = []

        for i, gene in enumerate(individual):
            if gene != 0:
                non_zeros_values.append((i, gene))

        if len(non_zeros_values) > 10:
            # non_zeros_values.sort(key=lambda data: data[1], reverse=True)
            # chosen_genes = non_zeros_values[:10]

            chosen_genes = random.sample(non_zeros_values, k=10)

            population = np.zeros(self.problem_size)

            for i, data in chosen_genes:
                population[i] = data

            return self.normalize_data(population.tolist())

        elif len(non_zeros_values) < 10:
            non_zero_indexes = [i for i, _ in non_zeros_values]
            zero_indexes = [i for i in range(50) if i not in non_zero_indexes]

            indices = random.sample(zero_indexes, k=10 - len(non_zero_indexes))
            values = np.random.uniform(0.01, 1, size=10)

            population = np.zeros(self.problem_size)

            for i, index in enumerate(indices):
                population[index] = values[i]

            return self.normalize_data(population.tolist())

        return self.normalize_data(individual)

    def rank_based_fitnesses(self, population, s):
        fitnesses = []
        fitness_values = []
        for i, pop in enumerate(population):
            calculated_fitness = self.fitness(pop)
            fitnesses.append((i, calculated_fitness))
            fitness_values.append(calculated_fitness)

        # scale for not have negetive fitness
        min_fitness = min(fitness_values)
        max_fitness = max(fitness_values)
        if min_fitness == max_fitness:
            max_fitness += 1

        for i, fitness in enumerate(fitness_values):
            fitnesses[i] = (
                fitnesses[i][0],
                ((fitness - min_fitness) / (max_fitness - min_fitness)),
            )

        fitnesses.sort(key=lambda val: val[1])

        rank_fitnesses = []
        for i, _ in enumerate(fitnesses):
            rank_fitnesses.append(
                (
                    fitnesses[i][0],
                    ((2 - s) / self.pop_size)
                    + (2 * i * (s - 1) / (self.pop_size * (self.pop_size - 1))),
                )
            )

        rank_fitnesses.sort(key=lambda val: val[0])

        return [r[1] for r in rank_fitnesses]
