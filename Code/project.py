from boston import BostonNetwork
from dijkstra import Dijkstra
from astar import AStar
import random

city = BostonNetwork("boston_roads.graphml")
G = city.getGraph()
print("Nodes:", city.getNodeCount())
print("Edges:", city.getEdgeCount())

s_i, t_i = random.sample(range(city.getNodeCount()), 2)
s, t = city.getNode(s_i), city.getNode(t_i)
print(f"\nS[{s_i}] = {s}\tT[{t_i}] = {t}")


d_solver = Dijkstra(G)
dijkstra_dist, dijkstra_ms = city.time_measure(d_solver.shortest_path, s, t)
dijkstra_path = d_solver.get_path()

print("\n--- Dijkstra Results ---")
print(f"Shortest distance: {dijkstra_dist:.3f} meters")
print(f"Runtime: {dijkstra_ms:.3f} ms")
print(f"Vertices in path: {len(dijkstra_path)}")
print(
    f"Popped: {d_solver.stats['nodes_popped']} | "
    f"Expanded: {d_solver.stats['nodes_expanded']} | "
    f"Relaxed: {d_solver.stats['edges_relaxed']}"
)


astar_solver = AStar(G)
astar_dist, astar_ms = city.time_measure(astar_solver.shortest_path, s, t)
astar_path = astar_solver.get_path()

print("\n--- A* Results ---")
print(f"Shortest distance: {astar_dist:.3f} meters")
print(f"Runtime: {astar_ms:.3f} ms")
print(f"Vertices in path: {len(astar_path)}")
print(
    f"Popped: {astar_solver.stats['nodes_popped']} | "
    f"Expanded: {astar_solver.stats['nodes_expanded']} | "
    f"Relaxed: {astar_solver.stats['edges_relaxed']}"
)


networkx_dist, networkx_ms = city.time_measure(city.shortest_path, s, t, "networkx")
networkx_path, _ = city.get_path(s, t, "networkx")

print("\n--- NetworkX Results ---")
print(f"Shortest distance: {networkx_dist:.3f} meters")
print(f"Runtime: {networkx_ms:.3f} ms")
print(f"Vertices in path: {len(networkx_path)}")