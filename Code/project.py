from boston import BostonNetwork
import random
import math

ID = 430266
#random.seed(ID)

data_path = "Data/boston_roads.graphml"
trials = 1

city = BostonNetwork(data_path)
print("Nodes:", city.getNodeCount())
print("Edges:", city.getEdgeCount())
print("Trials:", trials)

s_i, t_i = random.sample(range(city.getNodeCount()), 2)
s, t = city.getNode(s_i), city.getNode(t_i)
print(f"\nS[{s_i}] = {s}\tT[{t_i}] = {t}")


dijkstra_results = []

for i in range(trials):
    dijkstra_results.append(city.run_experiment(s, t, "dijkstra"))

dijkstra = dijkstra_results[0].copy()
dijkstra["runtime_ms"] = sum(r["runtime_ms"] for r in dijkstra_results) / trials

print("\n--- Dijkstra Results ---")
print(f"Shortest distance: {dijkstra['distance']:.3f} meters")
print(f"Average runtime: {dijkstra['runtime_ms']:.3f} ms")
print(f"Vertices in path: {dijkstra['vertices_in_path']}")
print(f"Vertices explored: {dijkstra['vertices_explored']}")


networkx_results = []

for i in range(trials):
    networkx_results.append(city.run_experiment(s, t, "networkx"))

networkx = networkx_results[0].copy()
networkx["runtime_ms"] = sum(r["runtime_ms"] for r in networkx_results) / trials

print("\n--- NetworkX Results ---")
print(f"Shortest distance: {networkx['distance']:.3f} meters")
print(f"Average runtime: {networkx['runtime_ms']:.3f} ms")
print(f"Vertices in path: {networkx['vertices_in_path']}")


city.visualize(s, t, "dijkstra")