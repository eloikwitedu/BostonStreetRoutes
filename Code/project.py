from boston import BostonNetwork
from dijkstra import Dijkstra
from astar import AStar
from bidirectional_dijkstra import BidirectionalDijkstra
import random

city = BostonNetwork("boston_roads.graphml")
G = city.getGraph()
print("Nodes:", city.getNodeCount())
print("Edges:", city.getEdgeCount())

s_i, t_i = random.sample(range(city.getNodeCount()), 2)
s, t = city.getNode(s_i), city.getNode(t_i)
print(f"\nS[{s_i}] = {s}\tT[{t_i}] = {t}")


def report(name, solver):
    dist, ms = city.time_measure(solver.shortest_path, s, t)
    path = solver.get_path()
    print(f"\n--- {name} Results ---")
    print(f"Shortest distance: {dist:.3f} meters")
    print(f"Runtime: {ms:.3f} ms")
    print(f"Vertices in path: {len(path)}")
    print(
        f"Popped: {solver.stats['nodes_popped']} | "
        f"Expanded: {solver.stats['nodes_expanded']} | "
        f"Relaxed: {solver.stats['edges_relaxed']}"
    )


report("Dijkstra", Dijkstra(G))
report("A*", AStar(G))
report("Bidirectional Dijkstra", BidirectionalDijkstra(G))

networkx_dist, networkx_ms = city.time_measure(city.shortest_path, s, t, "networkx")
networkx_path, _ = city.get_path(s, t, "networkx")

print("\n--- NetworkX Results ---")
print(f"Shortest distance: {networkx_dist:.3f} meters")
print(f"Runtime: {networkx_ms:.3f} ms")
print(f"Vertices in path: {len(networkx_path)}")
