from utils.data import Data
from utils.fitness import Fitness
from .mutation import DifferentialMutation
from utils.plot_result import PlotResult
from utils.population import Population
from .recombination import UniformCrossOver

F = 0.4
pop_size = 400
problem_size = 50
recombination_prob = 0.8
alpha = 0.5
iterations = 400

if __name__ == "__main__":
    data = Data()
    data.read_data()

    population = Population(pop_size=pop_size, problem_size=problem_size)
    fitness = Fitness(
        problem_size=problem_size,
        pop_size=pop_size,
        data=data,
    )

    mutation = DifferentialMutation(F=F)
    cross_over = UniformCrossOver(
        prob=recombination_prob,
        alpha=alpha,
    )

    population.create_population()

    for i in range(iterations):
        new_pop = []
        for j in range(len(population.pop)):
            mutated_child = mutation.mutation(population=population.pop, index=j)

            cross_over_child = cross_over.cross_over(
                parent=population.pop[j],
                mutated=mutated_child,
            )

            repair_child = fitness.repair(cross_over_child)

            if fitness.fitness(repair_child) > fitness.fitness(population.pop[j]):
                new_pop.append(repair_child)
            else:
                new_pop.append(population.pop[j])

        population.pop = new_pop
        new_pop.sort(key=lambda pop: fitness.fitness(pop), reverse=True)
        print(fitness.fitness(new_pop[0]))
    print(new_pop[0])

    plot = PlotResult(stock_names=data.stock_names)

    plot.plot_pie_chart(
        population.pop[0],
        need_show=True,
        title="best portfolio",
        filename="pie_chart_differential_algorithm",
    )
