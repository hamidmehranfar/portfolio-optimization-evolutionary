import random


class PolynomialMutation:
    def __init__(self, problem_size, etha):
        self.problem_size = problem_size
        self.etha = etha

    def mutation(self, individual, prob):
        child = []
        for gene in individual:
            if random.random() < prob:
                r = random.uniform(0, 1)

                if r <= 0.5:
                    mutated_gene = gene + (pow((2 * r), (1 / (1 + self.etha))) - 1) * (
                        gene
                    )

                else:
                    mutated_gene = gene + (
                        1 - pow((2 * (1 - r)), (1 / (1 + self.etha)))
                    ) * (1 - gene)

                if mutated_gene < 0:
                    mutated_gene = 0
                elif mutated_gene > 1:
                    mutated_gene = 1
                child.append(mutated_gene)
            else:
                child.append(gene)
        return child


class GaussianMutation:
    def __init__(self, problem_size, mu, sigma):
        self.problem_size = problem_size
        self.mu = mu
        self.sigma = sigma

    def mutation(self, individual, prob):
        child = []
        for i in range(len(individual)):

            if random.random() < prob:
                mutated_gene = individual[i] + random.gauss(self.mu, self.sigma)
            else:
                mutated_gene = individual[i]

            if mutated_gene < 0:
                mutated_gene = 0
            elif mutated_gene > 1:
                mutated_gene = 1
            child.append(mutated_gene)
        return child


class NonUniformMutation:
    def __init__(self, iterations_num):
        self.iterations_num = iterations_num
        self.b = 2

    def mutation(self, individual, gen, prob):
        if gen > 49:
            gen = 49
        child = []
        for i in range(len(individual)):
            if random.random() < prob:
                r = random.random()
                delta = 1 - (r ** ((1 - gen / self.iterations_num) ** self.b))

                if random.random() < 0.5:
                    mutated_gene = individual[i] * (1 - delta)
                else:
                    mutated_gene = individual[i] + delta * (1 - individual[i])

                if mutated_gene < 0:
                    mutated_gene = 0
                elif mutated_gene > 1:
                    mutated_gene = 1
                child.append(mutated_gene)
            else:
                child.append(individual[i])
        return child
