from boston import BostonNetwork
import random
import csv

data_path = "boston_roads.graphml"
output_path = "results.csv"

trials = 5
num_pairs = 1000

ID = 430266
random.seed(ID)

city = BostonNetwork(data_path)

print("Nodes:", city.getNodeCount())
print("Edges:", city.getEdgeCount())
print("Pairs:", num_pairs)
print("Trials:", trials)

algorithms = ["dijkstra", "astar", "bidirectional", "networkx"]
results = []


# Generate source-destination pairs
pairs = []

for i in range(num_pairs):
    s_i, t_i = random.sample(range(city.getNodeCount()), 2)
    s, t = city.getNode(s_i), city.getNode(t_i)

    pairs.append((s, t))


# Run experiments
for i, (s, t) in enumerate(pairs):

    for algorithm in algorithms:

        trial_results = []

        for j in range(trials):
            trial_results.append(
                city.run_experiment(s, t, algorithm)
            )

        result = trial_results[0].copy()

        result["runtime_ms"] = sum(
            r["runtime_ms"] for r in trial_results
        ) / trials

        result["pair"] = i + 1

        results.append(result)

    print(f"Completed pair {i + 1}/{num_pairs}")


# Export results to CSV
fields = [
    "pair",
    "source",
    "target",
    "algorithm",
    "distance",
    "runtime_ms",
    "vertices_in_path",
    "vertices_explored"
]

with open(output_path, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()
    writer.writerows(results)

print(f"\nResults exported to {output_path}")