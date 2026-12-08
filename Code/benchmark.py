import csv
import math
import random
import statistics
import time

from boston import BostonNetwork
from dijkstra import Dijkstra
from astar import AStar
from bidirectional_dijkstra import BidirectionalDijkstra


def get_bucket(distance_m):
    if distance_m < 3_000:
        return "Short (< 3 km)"
    if distance_m <= 10_000:
        return "Medium (3 - 10 km)"
    return "Long (> 10 km)"


def timed_run(solver, s, t):
    t0 = time.perf_counter()
    dist = solver.shortest_path(s, t)
    ms = 1000.0 * (time.perf_counter() - t0)
    return dist, ms, len(solver.get_path()), solver.stats


def run_benchmark(
    graph_path="boston_roads.graphml",
    csv_path="benchmark_results.csv",
    trials=100,
    seed=42,
):
    rng = random.Random(seed)
    city = BostonNetwork(graph_path)
    G = city.getGraph()
    node_count = city.getNodeCount()

    astar_solver = AStar(G)  # reused: builds a coordinate table once
    rows = []

    for trial_id in range(1, trials + 1):
        s_i, t_i = rng.sample(range(node_count), 2)
        s, t = city.getNode(s_i), city.getNode(t_i)

        d_dist, d_ms, d_len, d_stats = timed_run(Dijkstra(G), s, t)
        a_dist, a_ms, a_len, a_stats = timed_run(astar_solver, s, t)
        b_dist, b_ms, b_len, b_stats = timed_run(BidirectionalDijkstra(G), s, t)

        if not (math.isfinite(d_dist) or math.isfinite(a_dist) or math.isfinite(b_dist)):
            continue

        for name, dist in (("A*", a_dist), ("Bidirectional", b_dist)):
            assert math.isclose(d_dist, dist, rel_tol=1e-9, abs_tol=1e-6), (
                f"Mismatch for ({s}, {t}): Dijkstra={d_dist}, {name}={dist}"
            )

        d_exp = d_stats["nodes_expanded"]

        def reduction(exp):
            return round(100.0 * (1.0 - exp / d_exp), 2) if d_exp > 0 else ""

        rows.append(
            {
                "trial": trial_id,
                "source": s,
                "target": t,
                "distance_m": round(d_dist, 3),
                "bucket": get_bucket(d_dist),
                "path_vertices": d_len,
                "dijkstra_ms": round(d_ms, 4),
                "astar_ms": round(a_ms, 4),
                "bidir_ms": round(b_ms, 4),
                "astar_speedup_x": round(d_ms / a_ms, 3) if a_ms > 0 else "",
                "bidir_speedup_x": round(d_ms / b_ms, 3) if b_ms > 0 else "",
                "dijkstra_popped": d_stats["nodes_popped"],
                "astar_popped": a_stats["nodes_popped"],
                "bidir_popped": b_stats["nodes_popped"],
                "dijkstra_expanded": d_exp,
                "astar_expanded": a_stats["nodes_expanded"],
                "bidir_expanded": b_stats["nodes_expanded"],
                "astar_reduction_pct": reduction(a_stats["nodes_expanded"]),
                "bidir_reduction_pct": reduction(b_stats["nodes_expanded"]),
                "dijkstra_relaxed": d_stats["edges_relaxed"],
                "astar_relaxed": a_stats["edges_relaxed"],
                "bidir_relaxed": b_stats["edges_relaxed"],
            }
        )

    if not rows:
        print("No reachable (s, t) pairs found.")
        return

    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved {len(rows)} reachable trials (out of {trials} sampled) to {csv_path}\n")

    buckets = ["Short (< 3 km)", "Medium (3 - 10 km)", "Long (> 10 km)", "All Trips"]
    header = (
        f"{'Trip Bucket':<20} | {'Count':>5} | {'Dijkstra':>9} | {'A*':>8} | {'Bidir':>8} | "
        f"{'A* spd':>7} | {'Bidir spd':>9} | {'A* red.':>8} | {'Bidir red.':>10}"
    )
    print(header)
    print("-" * len(header))

    def mean_red(subset, key):
        vals = [r[key] for r in subset if r[key] != ""]
        return f"{statistics.mean(vals):.1f}%" if vals else "N/A"

    for label in buckets:
        subset = rows if label == "All Trips" else [r for r in rows if r["bucket"] == label]
        if not subset:
            continue

        d_mean = statistics.mean(r["dijkstra_ms"] for r in subset)
        a_mean = statistics.mean(r["astar_ms"] for r in subset)
        b_mean = statistics.mean(r["bidir_ms"] for r in subset)

        print(
            f"{label:<20} | {len(subset):>5} | {d_mean:>9.2f} | {a_mean:>8.2f} | {b_mean:>8.2f} | "
            f"{d_mean / a_mean if a_mean else 0:>6.2f}x | {d_mean / b_mean if b_mean else 0:>8.2f}x | "
            f"{mean_red(subset, 'astar_reduction_pct'):>8} | {mean_red(subset, 'bidir_reduction_pct'):>10}"
        )
    print("\n(times are mean ms per query; 'red.' = reduction in expanded nodes vs Dijkstra)")


if __name__ == "__main__":
    run_benchmark(trials=100, seed=42)
