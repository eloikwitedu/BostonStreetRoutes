import csv
import math
import random
import statistics
import time

from boston import BostonNetwork
from dijkstra import Dijkstra
from astar import AStar


def get_bucket(distance_m):
    if distance_m < 3_000:
        return "Short (< 3 km)"
    if distance_m <= 10_000:
        return "Medium (3 - 10 km)"
    return "Long (> 10 km)"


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

    astar_solver = AStar(G)
    rows = []

    for trial_id in range(1, trials + 1):
        s_i, t_i = rng.sample(range(node_count), 2)
        s, t = city.getNode(s_i), city.getNode(t_i)

        # Dijkstra
        d_solver = Dijkstra(G)
        t0 = time.perf_counter()
        d_dist = d_solver.shortest_path(s, t)
        d_ms = 1000.0 * (time.perf_counter() - t0)
        d_path_len = len(d_solver.get_path())

        # A*
        t0 = time.perf_counter()
        a_dist = astar_solver.shortest_path(s, t)
        a_ms = 1000.0 * (time.perf_counter() - t0)
        a_path_len = len(astar_solver.get_path())

        if not math.isfinite(d_dist) and not math.isfinite(a_dist):
            continue

        assert math.isclose(d_dist, a_dist, rel_tol=1e-9, abs_tol=1e-6), (
            f"Mismatch for ({s}, {t}): Dijkstra={d_dist}, A*={a_dist}"
        )

        d_stats = getattr(d_solver, "stats", {})
        a_stats = astar_solver.stats

        d_exp = d_stats.get("nodes_expanded", "")
        a_exp = a_stats["nodes_expanded"]
        exp_reduction_pct = (
            100.0 * (1.0 - (a_exp / d_exp)) if isinstance(d_exp, int) and d_exp > 0 else ""
        )

        rows.append(
            {
                "trial": trial_id,
                "source": s,
                "target": t,
                "distance_m": round(d_dist, 3),
                "bucket": get_bucket(d_dist),
                "path_vertices": a_path_len,
                "dijkstra_ms": round(d_ms, 4),
                "astar_ms": round(a_ms, 4),
                "speedup_x": round(d_ms / a_ms, 3) if a_ms > 0 else "",
                "dijkstra_popped": d_stats.get("nodes_popped", ""),
                "astar_popped": a_stats["nodes_popped"],
                "dijkstra_expanded": d_exp,
                "astar_expanded": a_exp,
                "node_reduction_pct": (
                    round(exp_reduction_pct, 2) if exp_reduction_pct != "" else ""
                ),
                "dijkstra_relaxed": d_stats.get("edges_relaxed", ""),
                "astar_relaxed": a_stats["edges_relaxed"],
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
        f"{'Trip Bucket':<20} | {'Count':>5} | {'Dijkstra (ms)':>13} | "
        f"{'A* (ms)':>9} | {'Speedup':>8} | {'Node Reduction':>14}"
    )
    print(header)
    print("-" * len(header))

    for label in buckets:
        subset = rows if label == "All Trips" else [r for r in rows if r["bucket"] == label]
        if not subset:
            continue

        d_mean = statistics.mean(r["dijkstra_ms"] for r in subset)
        a_mean = statistics.mean(r["astar_ms"] for r in subset)
        speedup = d_mean / a_mean if a_mean > 0 else 0.0

        reductions = [
            r["node_reduction_pct"]
            for r in subset
            if r["node_reduction_pct"] != ""
        ]
        red_str = f"{statistics.mean(reductions):.1f}%" if reductions else "N/A"

        print(
            f"{label:<20} | {len(subset):>5} | {d_mean:>13.3f} | "
            f"{a_mean:>9.3f} | {speedup:>7.2f}x | {red_str:>14}"
        )


if __name__ == "__main__":
    run_benchmark(trials=100, seed=42)