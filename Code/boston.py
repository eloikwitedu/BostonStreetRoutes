import osmnx as ox
import networkx as nx
import time

from dijkstra import Dijkstra

class BostonNetwork:
    def __init__(self, path):
        self.G = ox.load_graphml(path)
        self.nodes = list(self.G.nodes)

    def getGraph(self):
        return self.G

    def getNode(self, index):
        return self.nodes[index]

    def getNodeCount(self):
        return self.getGraph().number_of_nodes()

    def getEdgeCount(self):
            return self.getGraph().number_of_edges()

    def get_path(self, s, t, imp="dijkstra"):
        path = []

        match imp:
            case "networkx":
                try:
                    path = nx.shortest_path(
                        self.getGraph(),
                        source=s,
                        target=t,
                        weight="length"
                    )
                except nx.NetworkXNoPath:
                    path = []
            case "dijkstra":
                dijkstra = Dijkstra(self.getGraph())
                dijkstra.shortest_path(s, t)
                path = dijkstra.get_path()

        return path, len(path)

    def shortest_path(self, s, t, imp = "dijkstra"):
        distance = float('inf')

        match imp: 
            case "networkx":
                try:
                    distance = nx.shortest_path_length(
                        self.getGraph(),
                        source=s,
                        target=t,
                        weight="length"
                    )
                except nx.NetworkXNoPath:
                    distance = float('inf')
            case "dijkstra":
                dijkstra = Dijkstra(self.getGraph())
                distance = dijkstra.shortest_path(s, t)
        
        return distance


    def time_measure(self, func, *args):
        start_time = time.perf_counter()

        result = func(*args)

        elapsed = 1000 * (time.perf_counter() - start_time)

        return result, elapsed


    def run_experiment(self, s, t, imp="dijkstra"):
        match imp:
            case "networkx":
                distance, runtime = self.time_measure(
                    self.shortest_path, s, t, "networkx"
                )

                path, _ = self.get_path(s, t, "networkx")
                vertices_explored = None

            case "dijkstra":
                dijkstra = Dijkstra(self.G)

                distance, runtime = self.time_measure(
                    dijkstra.shortest_path, s, t
                )

                path = dijkstra.get_path()
                vertices_explored = dijkstra.getVerticesExplored()

        return {
            "source": s,
            "target": t,
            "algorithm": imp,
            "distance": distance,
            "runtime_ms": runtime,
            "vertices_in_path": len(path),
            "vertices_explored": vertices_explored
        }

    def visualize(self, s=None, t=None, imp="dijkstra"):
        if s is None or t is None:
            ox.plot_graph(
                self.G,
                node_size=2,
                edge_linewidth=0.5
            )
        else:
            path, _ = self.get_path(s, t, imp)

            if not path:
                return

            ox.plot_graph_route(
                self.G,
                path,
                route_color="red",
                route_linewidth=6,
                node_size=0,
                orig_dest_size=200
            )