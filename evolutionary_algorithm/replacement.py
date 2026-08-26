import random


class Replacement:
    def __init__(self, fitness) -> None:
        # self.best_individuals_num = best_individuals_num
        self.fitness = fitness

    def m_and_landa_replacement_with_elitism(
        self, population: list, offsprings: list, best_individuals_num
    ):
        population.sort(key=lambda pop: self.fitness.fitness(pop), reverse=True)
        offsprings.sort(key=lambda pop: self.fitness.fitness(pop), reverse=True)

        new_population = population[:best_individuals_num]
        new_population.extend(offsprings[: len(population) - best_individuals_num])

        return new_population

    def m_and_landa_replacement_with_elitism_v2(
        self, population: list, offsprings: list, best_individuals_num
    ):
        population.sort(key=lambda pop: self.fitness.fitness(pop), reverse=True)
        offsprings.sort(key=lambda pop: self.fitness.fitness(pop), reverse=True)

        new_population = population[:best_individuals_num]
        new_population.extend(offsprings[:best_individuals_num])
        new_population.extend(
            random.sample(offsprings, k=len(population) - 2 * best_individuals_num)
        )

        return new_population

    def m_and_landa_replacement_with_fitness(self, population: list, offsprings: list):
        new_population = population + offsprings
        new_population.sort(key=lambda pop: self.fitness.fitness(pop), reverse=True)

        return new_population[: len(population)]
