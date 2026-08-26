import random


class Selection:
    def scale(self, fitnesses):
        min_fitness = min(fitnesses)
        max_fitness = max(fitnesses)
        if min_fitness == max_fitness:
            max_fitness += 1

        for i, fitness in enumerate(fitnesses):
            fitnesses[i] = (fitness - min_fitness) / max_fitness - min_fitness

        fitness_sum = sum(fitnesses)
        return [f / fitness_sum for f in fitnesses]

    def stochastic_universal_sampling(
        self, population, fitnesses, need_scale=False
    ) -> list:
        if need_scale:
            fitnesses = self.scale(fitnesses)

        offsprings = []
        pop_size = len(population)
        r = random.uniform(0, 1 / pop_size)

        sum_fitnesses = 0

        offsprings_size = 0
        current_pop = 0

        while offsprings_size < pop_size:
            sum_fitnesses += fitnesses[current_pop]
            while r <= sum_fitnesses:
                offsprings.append(population[current_pop])
                offsprings_size += 1
                r = r + (1 / pop_size)
            current_pop += 1

        random.shuffle(offsprings)
        return offsprings

    def roulette_wheel_selection(self, population, fitnesses):
        fitnesses = self.scale(fitnesses)
        total_fitness = sum(fitnesses)
        selection_probs = [f / total_fitness for f in fitnesses]

        parents = []
        for _ in range(len(population)):
            cum_prob = 0
            r = random.random()
            for i, prob in enumerate(selection_probs):
                cum_prob += prob
                if cum_prob > r:
                    parents.append(population[i])
                    break
        return parents

    def tournament_selection(self, population, fitnesses, k):
        selected = []
        for _ in range(len(population)):
            tournament = []
            for _ in range(k):
                tournament.append(random.sample(range(len(population)), 1)[0])
            winner = max(tournament, key=lambda i: fitnesses[i])
            selected.append(population[winner])
        random.shuffle(selected)
        return selected
