import osmnx as ox
from minheap import MinHeap

class Dijkstra:
    def __init__(self, G):
        self.G = G

        self.vertices_explored = 0
        self.dist = {}
        self.parent = {}
        self.s = None
        self.t = None

    def shortest_path(self, s, t):
        # The Dijkstra min-heap pseudocode goes here
        vertices_explored = 0
        G = self.G
        dist, parent = {}, {}
        for v in G.nodes:
            dist[v] = float('inf')
            parent[v] = None
        dist[s] = 0

        Q = MinHeap()
        Q.insert(0, s)

        while not Q.is_empty():
            d, u = Q.extract_min()

            if d > dist[u]:
                continue

            vertices_explored += 1

            if u == t:
                self.vertices_explored = vertices_explored
                self.dist, self.parent, self.s, self.t = dist, parent, s, t
                return dist[t]

            for u, v, key, data in G.out_edges(u, keys=True, data=True):
                w = data["length"]
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    parent[v] = u

                    Q.insert(dist[v], v)

        self.vertices_explored = vertices_explored
        self.dist, self.parent, self.s, self.t = dist, parent, s, t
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

    def getVerticesExplored(self):
        return self.vertices_explored