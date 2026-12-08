import osmnx as ox
import networkx as nx
import time

from pathlib import Path
from dijkstra import Dijkstra
from astar import AStar
from bidirectional_dijkstra import BidirectionalDijkstra


class BostonNetwork:
    SOLVERS = {
        "dijkstra": Dijkstra,
        "astar": AStar,
        "bidirectional": BidirectionalDijkstra,
    }

    def __init__(self, path):
        p = Path(path)
        script_dir = Path(__file__).resolve().parent
        repo_dir = script_dir.parent

        candidates = [
            p,
            script_dir / p,
            script_dir / p.name,
            repo_dir / "Data" / p.name,
        ]

        resolved = next((c for c in candidates if c.exists()), None)
        if resolved is None:
            raise FileNotFoundError(
                f"Could not find graph file '{path}'. Checked: {[str(c) for c in candidates]}"
            )

        self.G = ox.load_graphml(resolved)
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

        if imp == "networkx":
            try:
                path = nx.shortest_path(self.getGraph(), source=s, target=t, weight="length")
            except nx.NetworkXNoPath:
                path = []
        elif imp in self.SOLVERS:
            solver = self.SOLVERS[imp](self.getGraph())
            solver.shortest_path(s, t)
            path = solver.get_path()
        else:
            raise ValueError(f"Unknown implementation: {imp}")

        return path, len(path)

    def shortest_path(self, s, t, imp="dijkstra"):
        if imp == "networkx":
            try:
                return nx.shortest_path_length(self.getGraph(), source=s, target=t, weight="length")
            except nx.NetworkXNoPath:
                return float("inf")
        if imp in self.SOLVERS:
            return self.SOLVERS[imp](self.getGraph()).shortest_path(s, t)
        raise ValueError(f"Unknown implementation: {imp}")

    def time_measure(self, func, *args):
        start_time = time.perf_counter()

        result = func(*args)

        elapsed = 1000 * (time.perf_counter() - start_time)

        return result, elapsed

    def run_experiment(self, s, t, imp="dijkstra"):
        G = self.getGraph()
        explored = ""

        if imp == "networkx":
            t0 = time.perf_counter()
            try:
                dist, path = nx.single_source_dijkstra(G, s, t, weight="length")
            except nx.NetworkXNoPath:
                dist, path = float("inf"), []
            elapsed = 1000 * (time.perf_counter() - t0)
        elif imp in self.SOLVERS:
            solver = self.SOLVERS[imp](G)  # construction stays outside the timer
            t0 = time.perf_counter()
            dist = solver.shortest_path(s, t)
            elapsed = 1000 * (time.perf_counter() - t0)
            path = solver.get_path()
            explored = solver.stats["nodes_expanded"]
        else:
            raise ValueError(f"Unknown implementation: {imp}")

        return {
            "source": s,
            "target": t,
            "algorithm": imp,
            "distance": dist,
            "runtime_ms": elapsed,
            "vertices_in_path": len(path),
            "vertices_explored": explored,
        }
