# Portfolio Optimization with Evolutionary and Differential Algorithms

This repository contains Python implementations of two population-based optimization methods for portfolio optimization:

- Evolutionary Algorithm
- Differential Evolution

The project represents a portfolio as a vector of asset weights and searches for portfolios with improved fitness under a cardinality constraint.

---

## Project Overview

Each candidate solution is represented as a vector of portfolio weights.

The current implementation uses:

- `50` decision variables
- exactly up to `10` selected assets after the repair step
- non-negative portfolio weights
- normalized portfolio weights whose sum is `1`

Two optimization approaches are implemented and share common utilities for:

- dataset loading
- population initialization
- fitness calculation
- portfolio repair
- plotting results

---

## Repository Structure

```text
code/
├── differential_algorithm/
│   ├── differential_algorithm.py
│   ├── mutation.py
│   └── recombination.py
├── evolutionary_algorithm/
│   ├── evolution_algorithm.py
│   ├── mutation.py
│   ├── recombination.py
│   ├── replacement.py
│   └── selection.py
└── utils/
    ├── data.py
    ├── fitness.py
    ├── plot_result.py
    └── population.py
```

---

## Dataset

The project expects a file named:

```text
Dataset.csv
```

The dataset is loaded by `utils/data.py`.

The current source code assumes that each row contains:

1. a time-period or week identifier
2. stock-return values
3. a final `Rf` value

The optimization scripts currently use:

```python
problem_size = 50
```

so the implementation is designed around `50` portfolio assets.

---

## Portfolio Representation

A candidate portfolio is represented as a list of real-valued weights:

```text
[w1, w2, w3, ..., w50]
```

The population generator initially selects `10` asset indices and assigns normalized positive weights to them.

Example conceptual representation:

```text
[0.00, 0.15, 0.00, 0.10, ..., 0.20, ..., 0.00]
```

The selected weights are normalized so that:

```text
sum(weights) = 1
```

---

## Fitness Function

The current implementation calculates a return difference for every market observation:

```text
difference = Rf - weighted_portfolio_return
```

and evaluates a candidate using:

```text
mean(differences) / standard_deviation(differences)
```

This value is used as the optimization fitness.

---

# Evolutionary Algorithm

The main implementation is located in:

```text
evolutionary_algorithm/evolution_algorithm.py
```

## Current Configuration

```text
Population size        = 400
Problem size           = 50
Iterations             = 300
Mutation probability   = 0.01
Crossover probability  = 0.90
Elitism size           = 20
Number of runs         = 5
```

The current active configuration uses:

- Tournament Selection
- Rank-based fitness
- Blend Crossover
- Gaussian Mutation
- Elitist replacement

Several alternative operators are also implemented.

---

## Selection Operators

The project includes:

### Stochastic Universal Sampling

Implemented in:

```text
evolutionary_algorithm/selection.py
```

### Roulette-Wheel Selection

Implemented in:

```text
evolutionary_algorithm/selection.py
```

### Tournament Selection

The current experiment uses tournament selection with:

```python
k = 10
```

---

## Recombination Operators

The following real-valued recombination operators are available:

### Blend Crossover

Implemented by:

```python
BlendCrossOver
```

The current evolutionary experiment uses this operator.

### Simulated Binary Crossover

Implemented by:

```python
BinarySimulatedCrossOver
```

This implementation is available in the project but is not active in the current main experiment.

---

## Mutation Operators

Three mutation operators are implemented:

### Gaussian Mutation

```python
GaussianMutation
```

This is the mutation method currently used by the main evolutionary experiment.

### Polynomial Mutation

```python
PolynomialMutation
```

### Non-Uniform Mutation

```python
NonUniformMutation
```

The last two methods are available as alternative experimental configurations.

---

## Replacement Strategies

The following replacement strategies are implemented:

- elitist `(μ + λ)`-style replacement
- an alternative elitist replacement
- fitness-based parent-offspring replacement

The current main experiment uses:

```python
m_and_landa_replacement_with_elitism
```

---

## Dynamic Parameters

Some evolutionary parameters change during optimization.

The rank-selection pressure parameter `s` changes across the run:

```text
Initial        = 1.5
After 1/3      = 1.7
After 2/3      = 2.0
```

The mutation probability also changes:

```text
Initial        = 0.01
After 1/3      = 0.05
After 2/3      = 0.01
```

---

# Differential Evolution

The Differential Evolution implementation is located in:

```text
differential_algorithm/differential_algorithm.py
```

## Current Configuration

```text
F                     = 0.4
Population size       = 400
Problem size          = 50
Recombination prob.   = 0.8
Iterations            = 400
```

---

## Differential Mutation

Mutation generates a candidate based on three randomly selected population members.

Conceptually:

```text
v = x1 + F × (x2 - x3)
```

Generated values are clipped to:

```text
[0, 1]
```

---

## Recombination

The Differential Evolution implementation uses a uniform crossover between:

- the current portfolio
- the mutated candidate

The resulting child is repaired before fitness comparison.

---

## Greedy Replacement

After mutation, crossover, and repair, the new solution replaces the current solution only when:

```text
fitness(new_solution) > fitness(current_solution)
```

---

# Portfolio Repair

The `Fitness.repair()` method attempts to maintain the portfolio constraints.

Its responsibilities include:

- limiting the number of non-zero weights
- adding assets when too few are selected
- normalizing portfolio weights

The final portfolio is intended to satisfy:

```text
0 <= weight <= 1
sum(weights) = 1
```

and the implementation is designed around selecting `10` assets.

---

# Result Visualization

The project contains plotting utilities in:

```text
utils/plot_result.py
```

Available plots include:

- best portfolio pie chart
- convergence curve for each run
- combined convergence plot
- mean convergence plot
- mean and standard deviation across runs

Typical generated files include:

```text
pie_chart.png
pie_chart_differential_algorithm.png
pie_for_run_0.png
run_0_converage.png
run_all_converage.png
mean_coverage.png
mean_std_runs.png
```

---

# Requirements

The project uses:

```text
numpy
matplotlib
```

A compatible Python installation is also required.

Install the dependencies with:

```bash
pip install numpy matplotlib
```

---

# Running the Project

Because the source code uses package-style imports, run the scripts from inside the `code` directory.

Example:

```bash
cd code
```

## Evolutionary Algorithm

```bash
python -m evolutionary_algorithm.evolution_algorithm
```

## Differential Evolution

```bash
python -m differential_algorithm.differential_algorithm
```

Before running either command, make sure that:

```text
Dataset.csv
```

is available in the working directory expected by `utils/data.py`.

---

# License

No license is included in the supplied archive.
