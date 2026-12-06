import math
from minheap import MinHeap


def haversine_meters(lat1, lon1, lat2, lon2):
    """Great-circle distance in meters between two (lat, lon) points."""
    earth_radius_m = 6_371_000.0

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)

    a = (
        math.sin(d_phi / 2.0) ** 2
        + math.cos(phi1) * math.cos(phi2) * (math.sin(d_lambda / 2.0) ** 2)
    )
    c = 2.0 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return earth_radius_m * c


class AStar:
    def __init__(self, G):
        self.G = G
        self.g_score = {}
        self.parent = {}
        self.s = None
        self.t = None
        self.coords = {
            node: (data["y"], data["x"])
            for node, data in G.nodes(data=True)
            if "y" in data and "x" in data
        }
        self.stats = {
            "nodes_popped": 0,
            "nodes_expanded": 0,
            "edges_relaxed": 0,
        }

    def _heuristic(self, u, t):
        if u not in self.coords or t not in self.coords:
            return 0.0
        lat1, lon1 = self.coords[u]
        lat2, lon2 = self.coords[t]
        return haversine_meters(lat1, lon1, lat2, lon2)

    def shortest_path(self, s, t):
        G = self.G
        g_score = {v: float("inf") for v in G.nodes}
        parent = {v: None for v in G.nodes}
        closed = set()
        stats = {
            "nodes_popped": 0,
            "nodes_expanded": 0,
            "edges_relaxed": 0,
        }

        if s not in G or t not in G:
            self.g_score, self.parent, self.s, self.t, self.stats = (
                g_score,
                parent,
                s,
                t,
                stats,
            )
            return float("inf")

        g_score[s] = 0.0
        open_set = MinHeap()
        open_set.insert(self._heuristic(s, t), s)

        while not open_set.is_empty():
            _, u = open_set.extract_min()
            stats["nodes_popped"] += 1

            if u in closed:
                continue

            if u == t:
                self.g_score, self.parent, self.s, self.t, self.stats = (
                    g_score,
                    parent,
                    s,
                    t,
                    stats,
                )
                return g_score[t]

            closed.add(u)
            stats["nodes_expanded"] += 1

            for _, v, _, data in G.out_edges(u, keys=True, data=True):
                if v in closed:
                    continue

                w = data["length"]
                tentative_g = g_score[u] + w

                if tentative_g < g_score[v]:
                    g_score[v] = tentative_g
                    parent[v] = u
                    f_score = tentative_g + self._heuristic(v, t)
                    open_set.insert(f_score, v)
                    stats["edges_relaxed"] += 1

        self.g_score, self.parent, self.s, self.t, self.stats = (
            g_score,
            parent,
            s,
            t,
            stats,
        )
        return float("inf")

    def get_path(self):
        if self.t is None or self.g_score.get(self.t, float("inf")) == float("inf"):
            return []

        path = []
        current = self.t

        while current is not None:
            path.append(current)
            current = self.parent[current]

        path.reverse()
        return path