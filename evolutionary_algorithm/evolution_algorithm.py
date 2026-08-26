from utils.data import Data
from utils.fitness import Fitness
from evolutionary_algorithm.mutation import (
    GaussianMutation,
    NonUniformMutation,
    PolynomialMutation,
)
from utils.plot_result import PlotResult
from utils.population import Population
from evolutionary_algorithm.recombination import (
    BinarySimulatedCrossOver,
    BlendCrossOver,
)
from evolutionary_algorithm.replacement import Replacement
from evolutionary_algorithm.selection import Selection
from statistics import mean

pop_size = 400
problem_size = 50
iterations = 300
etha = 20
mutation_prob = 0.01
mutation_mu = 0
mutation_sigma = 1
recombination_prob = 0.9
alpha = 0.5
binary_simulated_etha = 20
s = 1.5
elitism_num = 20
run_num = 5

if __name__ == "__main__":
    data = Data()
    data.read_data()

    plot = PlotResult(stock_names=data.stock_names)

    population = Population(pop_size=pop_size, problem_size=problem_size)
    fitness = Fitness(
        problem_size=problem_size,
        pop_size=pop_size,
        data=data,
    )
    # mutation = PolynomialMutation(etha=etha, problem_size=problem_size)
    mutation = GaussianMutation(
        problem_size=problem_size,
        mu=mutation_mu,
        sigma=mutation_sigma,
    )
    # mutation = NonUniformMutation(iterations_num=iterations)
    # cross_over = BinarySimulatedCrossOver(etha=binary_simulated_etha)
    cross_over = BlendCrossOver(alpha=alpha)
    selection = Selection()
    replacement = Replacement(fitness=fitness)

    plot.ave_fitness_ave_run_histories = [0 for _ in range(iterations)]
    for k in range(run_num):
        plot.best_fitness_histories[k] = []
        plot.best_pop_histories[k] = []
        plot.ave_fitness_histories[k] = []

        population.create_population()
        for i in range(iterations):
            if i == int(iterations / 3):
                s = 1.7
            elif i == int(iterations * 2 / 3):
                s = 2
            # parents = selection.stochastic_universal_sampling(
            #     population=population.pop,
            #     fitnesses=fitness.rank_based_fitnesses(population=population.pop, s=s),
            # )
            # parents = selection.stochastic_universal_sampling(
            #     population=population.pop,
            #     fitnesses=[fitness.fitness(pop) for pop in population.pop],
            #     need_scale=True,
            # )
            # parents = selection.roulette_wheel_selection(
            #     population=population.pop,
            #     fitnesses=fitness.rank_based_fitnesses(population=population.pop, s=s),
            # )
            # parents = selection.roulette_wheel_selection(
            #     population=population.pop,
            #     fitnesses=[fitness.fitness(pop) for pop in population.pop],
            # )
            parents = selection.tournament_selection(
                k=10,
                population=population.pop,
                fitnesses=fitness.rank_based_fitnesses(population=population.pop, s=s),
            )
            # parents = selection.tournament_selection(
            #     k=10,
            #     population=population.pop,
            #     fitnesses=[fitness.fitness(pop) for pop in population.pop],
            # )

            # if i == int(iterations / 3):
            #     recombination_prob = 0.9
            # if i == int(iterations * 2 / 3):
            #     recombination_prob = 1

            cross_over_offspring = []
            for j in range(int(len(parents) / 2)):
                cross_over_offspring.extend(
                    cross_over.cross_over(
                        prob=recombination_prob,
                        parent1=parents[2 * j],
                        parent2=parents[2 * j + 1],
                    )
                )

            if i == int(iterations / 3):
                mutation_prob = 0.05
            if i == int(iterations * 2 / 3):
                mutation_prob = 0.01

            mutated_offspring = []
            for pop in cross_over_offspring:
                mutated_offspring.append(
                    fitness.repair(mutation.mutation(pop, mutation_prob)),
                )

            population.pop = replacement.m_and_landa_replacement_with_elitism(
                population=population.pop,
                offsprings=mutated_offspring,
                best_individuals_num=elitism_num,
            )
            # population.pop = replacement.m_and_landa_replacement_with_elitism_v2(
            #     population=population.pop,
            #     offsprings=mutated_offspring,
            #     best_individuals_num=elitism_num,
            # )
            # population.pop = replacement.m_and_landa_replacement_with_fitness(
            #     population=population.pop,
            #     offsprings=mutated_offspring,
            # )
            fitnesses = [fitness.fitness(pop) for pop in population.pop]

            plot.best_fitness_histories[k].append(fitnesses[0])
            plot.best_pop_histories[k].append(population.pop[0])
            plot.ave_fitness_histories[k].append(mean(fitnesses))
            plot.ave_fitness_ave_run_histories[i] += fitnesses[0]

            print(fitnesses[0])
        print(population.pop[0])

    plot.plot_pie_chart(
        population.pop[0],
        need_show=True,
        title="best portfolio",
        filename="pie_chart",
    )

    for key, bests in plot.best_pop_histories.items():
        plot.plot_pie_chart(
            bests[-1],
            need_show=False,
            title=f"best for run {key + 1}",
            filename=f"pie_for_run_{key}",
        )
    plot.plot_coverage_all(iterations=iterations)
    plot.plot_coverage_one_by_one(iterations=iterations)
    plot.plot_mean_coverage(iterations=iterations)
    plot.plot_mean_runs()
