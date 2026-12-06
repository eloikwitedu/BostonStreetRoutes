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
