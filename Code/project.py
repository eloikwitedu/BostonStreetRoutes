from boston import BostonNetwork
import random

city = BostonNetwork("boston_roads.graphml")
print("Nodes:", city.getNodeCount())
print("Edges:", city.getEdgeCount())

s_i, t_i = random.sample(range(city.getNodeCount()), 2)
s, t = city.getNode(s_i), city.getNode(t_i)
print(f"\nS[{s_i}] = {s}\tT[{t_i}] = {t}")


dijkstra = city.time_measure(city.shortest_path, s, t, "dijkstra")

print("\n--- Dijkstra Results ---")
print(f"Shortest distance: {dijkstra[0]:.3f} meters")
print(f"Runtime: {dijkstra[1]:.3f} ms")
print(f"Vertices in path: {city.get_path(s, t, "dijkstra")[1]}")


networkx = city.time_measure(city.shortest_path, s, t, "networkx")

print("\n--- NetworkX Results ---")
print(f"Shortest distance: {networkx[0]:.3f} meters")
print(f"Runtime: {networkx[1]:.3f} ms")
print(f"Vertices in path: {city.get_path(s, t, "networkx")[1]}")