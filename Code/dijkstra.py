import osmnx as ox
from minheap import MinHeap


class Dijkstra:
    def __init__(self, G):
        self.G = G

        self.dist = {}
        self.parent = {}
        self.s = None
        self.t = None
        self.stats = {
            "nodes_popped": 0,
            "nodes_expanded": 0,
            "edges_relaxed": 0,
        }

    def shortest_path(self, s, t):
        # The Dijkstra min-heap pseudocode goes here
        G = self.G
        dist, parent = {}, {}
        for v in G.nodes:
            dist[v] = float('inf')
            parent[v] = None
        dist[s] = 0

        stats = {
            "nodes_popped": 0,
            "nodes_expanded": 0,
            "edges_relaxed": 0,
        }

        Q = MinHeap()
        Q.insert(0, s)

        while not Q.is_empty():
            d, u = Q.extract_min()
            stats["nodes_popped"] += 1

            if d > dist[u]:
                continue

            if u == t:
                self.dist, self.parent, self.s, self.t, self.stats = (
                    dist,
                    parent,
                    s,
                    t,
                    stats,
                )
                return dist[t]

            stats["nodes_expanded"] += 1

            for u, v, key, data in G.out_edges(u, keys=True, data=True):
                w = data["length"]
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    parent[v] = u

                    Q.insert(dist[v], v)
                    stats["edges_relaxed"] += 1

        self.dist, self.parent, self.s, self.t, self.stats = (
            dist,
            parent,
            s,
            t,
            stats,
        )
        return float('inf')

    def get_path(self):
        # Reconstruct the shortest path using predecessors
        if self.t is None or self.dist[self.t] == float('inf'):
            return []

        path = []
        current = self.t

        while current is not None:
            path.append(current)
            current = self.parent[current]

        path.reverse()
        return path