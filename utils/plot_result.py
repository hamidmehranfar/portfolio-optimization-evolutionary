from statistics import mean, stdev
import matplotlib.pyplot as plt


class PlotResult:
    def __init__(self, stock_names):
        self.labels = stock_names
        self.best_fitness_histories = {}
        self.best_pop_histories = {}
        self.ave_fitness_histories = {}
        self.ave_fitness_ave_run_histories = []

    def plot_pie_chart(self, values, need_show, title, filename):
        x_values = []
        labels = []
        for i in range(len(values)):
            if values[i] != 0:
                x_values.append(values[i])
                labels.append(self.labels[i])

        plt.figure(figsize=(10, 7))
        wedges, texts, autotexts = plt.pie(x=x_values, autopct="%1.1f%%")
        plt.title(title)
        plt.legend(
            wedges,
            labels,
            title="stock",
            loc="center left",
            bbox_to_anchor=(1, 0, 0.5, 1),
        )
        plt.tight_layout()
        plt.savefig(f"{filename}.png")

        if need_show:
            plt.show()

    def plot_coverage_one_by_one(self, iterations):
        X = [i + 1 for i in range(iterations)]
        for key, value in self.best_fitness_histories.items():
            plt.figure(figsize=(10, 8))
            plt.plot(X, value)
            plt.title(f"run {key}")
            plt.savefig(f"run_{key}_converage.png")

    def plot_coverage_all(self, iterations):
        X = [i + 1 for i in range(iterations)]
        plt.figure(figsize=(10, 8))

        colors = ["blue", "red", "green", "orange", "purple"]
        for key, value in self.best_fitness_histories.items():
            plt.plot(
                X,
                value,
                color=colors[key],
                alpha=0.7,
                linewidth=1.5,
                label=f"run {key+1}",
            )

        plt.title(f"run {key}")
        plt.savefig(f"run_all_converage.png")

    def plot_mean_coverage(self, iterations):
        X = [i + 1 for i in range(iterations)]
        self.ave_fitness_ave_run_histories = [
            val / 5 for val in self.ave_fitness_ave_run_histories
        ]

        plt.figure(figsize=(10, 8))

        for key, value in self.best_fitness_histories.items():
            plt.plot(
                X,
                self.ave_fitness_ave_run_histories,
                color="blue",
                alpha=0.7,
                linewidth=1.5,
            )

        plt.title(f"mean coverage")
        plt.savefig(f"mean_coverage.png")

    def plot_mean_runs(self):
        X = [i + 1 for i in range(5)]
        means = [mean(val) for val in self.ave_fitness_histories.values()]
        stds = [stdev(val) for val in self.ave_fitness_histories.values()]

        plt.figure(figsize=(10, 8))

        plt.bar(X, means, yerr=stds, capsize=5)
        plt.xticks(X, [f"Run {x}" for x in X])
        plt.ylabel("Sharpe Ratio")
        plt.title("Mean ± Std of Sharpe for 5 Runs")

        plt.savefig(f"mean_std_runs.png")
