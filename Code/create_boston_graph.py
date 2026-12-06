# https://github.com/gboeing/osmnx-examples/blob/main/notebooks/05-save-load-networks.ipynb
"""Download and save Boston's drivable road network as GraphML."""

from pathlib import Path

import osmnx as ox


OUTPUT_FILE = Path(__file__).resolve().parent / "boston_roads.graphml"


def main():
    if OUTPUT_FILE.exists():
        print(f"Graph already exists: {OUTPUT_FILE}")
        print("Delete the file if you want to download it again.")
        return

    print("Downloading Boston's drivable road network...")
    graph = ox.graph_from_place(
        "Boston, Massachusetts, USA",
        network_type="drive",
    )

    ox.save_graphml(graph, filepath=OUTPUT_FILE)
    print(f"Saved graph to: {OUTPUT_FILE}")
    print(f"Nodes: {len(graph.nodes):,}")
    print(f"Edges: {len(graph.edges):,}")


if __name__ == "__main__":
    main()
