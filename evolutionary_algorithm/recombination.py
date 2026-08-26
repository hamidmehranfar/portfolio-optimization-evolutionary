import random


class BlendCrossOver:
    def __init__(self, alpha):
        self.alpha = alpha

    def cross_over(self, parent1, parent2, prob):
        r = random.uniform(0, 1)
        if r < prob:
            child1 = []
            child2 = []
            for i in range(len(parent1)):
                d = abs(parent1[i] - parent2[i])

                lower = parent1[i] if parent1[i] < parent2[i] else parent2[i]
                upper = parent1[i] if parent1[i] > parent2[i] else parent2[i]

                lower_bound = lower - self.alpha * d
                if lower_bound < 0:
                    lower_bound = 0
                upper_bound = upper + self.alpha * d
                if upper_bound > 1:
                    upper_bound = 1

                value1 = random.uniform(lower_bound, upper_bound)
                value2 = random.uniform(lower_bound, upper_bound)

                child1.append(value1)
                child2.append(value2)

            return [child1, child2]
        return [parent1, parent2]


class BinarySimulatedCrossOver:
    def __init__(self, etha):
        self.etha = etha

    def cross_over(self, parent1, parent2, prob):
        random_prob = random.random()
        if random_prob < prob:
            r = random.random()

            if r <= 0.5:
                B = (2 * r) ** (1 / (1 + self.etha))
            else:
                B = (1 / (2 * (1 - r))) ** (1 / (1 + self.etha))

            child1 = []
            child2 = []
            for i in range(len(parent1)):
                child1_value = 0.5 * ((1 - B) * parent1[i] + (1 + B) * parent2[i])
                if child1_value < 0:
                    child1_value = 0
                if child1_value > 1:
                    child1_value = 1
                child1.append(child1_value)

                child2_value = 0.5 * ((1 + B) * parent1[i] + (1 - B) * parent2[i])
                if child2_value < 0:
                    child2_value = 0
                if child2_value > 1:
                    child2_value = 1
                child2.append(child2_value)

            return [child1, child2]
        else:
            return [parent1, parent2]
