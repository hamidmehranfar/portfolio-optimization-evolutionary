import random


class UniformCrossOver:
    def __init__(self, prob, alpha):
        self.prob = prob
        self.alpha = alpha

    def cross_over(self, parent, mutated):
        if random.random() < self.prob:
            child = []
            for i in range(len(parent)):
                if random.random() < 0.5:
                    child.append(parent[i])
                else:
                    child.append(mutated[i])

            return child
        else:
            return parent
