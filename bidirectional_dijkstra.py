from minheap import MinHeap


class BidirectionalDijkstra:
    """
    Bidirectional Dijkstra on a directed (Multi)DiGraph with a "length" edge weight.

    - The forward search starts at s and follows out-edges.
    - The backward search starts at t and follows in-edges (i.e. the reversed graph).
    - Each iteration expands whichever side has the smaller minimum key.
    - Stops when top_forward + top_backward >= best known s-t distance.
    """

    def __init__(self, G):
        self.G = G

        self.dist_f = {}
        self.dist_b = {}
        self.parent_f = {}
        self.parent_b = {}
        self.meeting = None
        self.best = float("inf")
        self.s = None
        self.t = None
        self.stats = {
            "nodes_popped": 0,
            "nodes_expanded": 0,
            "edges_relaxed": 0,
        }

    def shortest_path(self, s, t):
        G = self.G
        inf = float("inf")

        # Sparse dicts: only nodes actually reached get an entry.
        dist_f, dist_b = {s: 0.0}, {t: 0.0}
        parent_f, parent_b = {s: None}, {t: None}
        closed_f, closed_b = set(), set()
        stats = {"nodes_popped": 0, "nodes_expanded": 0, "edges_relaxed": 0}

        best, meeting = inf, None

        def save():
            self.dist_f, self.dist_b = dist_f, dist_b
            self.parent_f, self.parent_b = parent_f, parent_b
            self.best, self.meeting = best, meeting
            self.s, self.t, self.stats = s, t, stats

        if s not in G or t not in G:
            save()
            return inf

        if s == t:
            best, meeting = 0.0, s
            save()
            return 0.0

        Qf, Qb = MinHeap(), MinHeap()
        Qf.insert(0.0, s)
        Qb.insert(0.0, t)

        while not Qf.is_empty() and not Qb.is_empty():
            # Termination: no unexplored path can beat `best`.
            if Qf.peek_priority() + Qb.peek_priority() >= best:
                break

            if Qf.peek_priority() <= Qb.peek_priority():
                # ---- forward step ----
                d, u = Qf.extract_min()
                stats["nodes_popped"] += 1
                if u in closed_f or d > dist_f[u]:
                    continue
                closed_f.add(u)
                stats["nodes_expanded"] += 1

                for _, v, _, data in G.out_edges(u, keys=True, data=True):
                    nd = d + data["length"]
                    if nd < dist_f.get(v, inf):
                        dist_f[v] = nd
                        parent_f[v] = u
                        Qf.insert(nd, v)
                        stats["edges_relaxed"] += 1
                    if v in dist_b and nd + dist_b[v] < best:
                        best = nd + dist_b[v]
                        meeting = v
            else:
                # ---- backward step (walk edges in reverse) ----
                d, u = Qb.extract_min()
                stats["nodes_popped"] += 1
                if u in closed_b or d > dist_b[u]:
                    continue
                closed_b.add(u)
                stats["nodes_expanded"] += 1

                for v, _, _, data in G.in_edges(u, keys=True, data=True):
                    nd = d + data["length"]
                    if nd < dist_b.get(v, inf):
                        dist_b[v] = nd
                        parent_b[v] = u  # next node on the way to t
                        Qb.insert(nd, v)
                        stats["edges_relaxed"] += 1
                    if v in dist_f and nd + dist_f[v] < best:
                        best = nd + dist_f[v]
                        meeting = v

        save()
        return best

    def get_path(self):
        if self.meeting is None or self.best == float("inf"):
            return []

        # s -> meeting (follow forward parents, then reverse)
        left = []
        cur = self.meeting
        while cur is not None:
            left.append(cur)
            cur = self.parent_f[cur]
        left.reverse()

        # meeting -> t (follow backward parents, which point toward t)
        right = []
        cur = self.parent_b[self.meeting]
        while cur is not None:
            right.append(cur)
            cur = self.parent_b[cur]

        return left + right
